#!/usr/bin/env python3
"""
kairos_export.py
Converts a Kairos Airtable CSV export (Timeline Export view) into
individual JSON files organized by sphere under /data/{sphere_id}/.

Usage:
    python3 kairos_export.py

Expects kairos_export.csv in the current working directory.
Writes output to ./data/{sphere_id}/{entry_id}.json
"""

import csv
import json
import os
import sys
from pathlib import Path

# ------------------------------------------------------------------ #
# Configuration
# ------------------------------------------------------------------ #

INPUT_FILE = "kairos_export.csv"
OUTPUT_DIR = Path("data")

# Maps the Sphere display name (as it appears in Airtable's linked
# record export) to the sphere_id used in folder paths and Entry IDs.
# Update these if Sphere Reference display names change.
SPHERE_ID_MAP = {
    "Enterprise Technology & AI": "tech",
    "Regulation & Policy": "regulation",
    "Economic & Investment Signals": "economic",
    "Health & Biotech": "health",
    "Climate & Energy Transition": "climate",
    "Infrastructure & Built Environment": "infra",
    "Workforce & Labor": "workforce",
    "Space & Defense": "space",
}

# Fields to exclude entirely from the JSON output.
# These must never appear in the public dataset.
EXCLUDED_FIELDS = {
    "Internal Notes",
    "Slug",
    "Quality Score",
    "Submission Source",
    "Published",
    "Date Added",
    "Last Updated",
    "Submitter Name",
    "Submitter Email",
}

# Fields that should be parsed as lists (comma-separated in CSV export).
LIST_FIELDS = {"Tags", "Child Entry IDs"}

# Fields that should be parsed as booleans.
# Airtable exports checkboxes as "" (unchecked) or "checked" (checked).
BOOLEAN_FIELDS = {"Date Is Range", "Has Convergences"}

# Fields that should be omitted from output if empty.
OPTIONAL_FIELDS = {
    "Implications",
    "Parent Entry ID",
    "Child Entry IDs",
    "Has Convergences",
    "Date Is Range",
}

# ------------------------------------------------------------------ #
# Field name to JSON key mapping
# Converts Airtable display names to JSON schema keys.
# ------------------------------------------------------------------ #

FIELD_KEY_MAP = {
    "Entry ID": "id",
    "Title": "title",
    "Institution": "institution",
    "Source URL": "source_url",
    "Source Type": "source_type",
    "Sphere": "sphere",
    "Sphere ID": "sphere_id",
    "Sector": "sector",
    "Date Announced": "date_announced",
    "Date Target": "date_target",
    "Date Is Range": "date_range",
    "Confidence Level": "confidence_level",
    "Status": "status",
    "Summary": "summary",
    "Implications": "implications",
    "Tags": "tags",
    "Parent Entry ID": "parent_entry_id",
    "Child Entry IDs": "child_entry_ids",
    "Has Convergences": "has_convergences",
}

# ------------------------------------------------------------------ #
# Helper functions
# ------------------------------------------------------------------ #

def parse_boolean(value: str) -> bool:
    """Convert Airtable checkbox export value to Python bool."""
    return value.strip().lower() in ("checked", "true", "1", "yes")


def parse_list(value: str) -> list:
    """Convert a comma-separated string to a list of stripped strings."""
    if not value.strip():
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def parse_field(field_name: str, value: str):
    """Parse a CSV field value into the appropriate Python type."""
    if field_name in BOOLEAN_FIELDS:
        return parse_boolean(value)
    if field_name in LIST_FIELDS:
        return parse_list(value)
    return value.strip() if value else None


def get_sphere_id(sphere_display_name: str) -> str:
    """Resolve sphere display name to sphere_id. Falls back to lowercase."""
    return SPHERE_ID_MAP.get(
        sphere_display_name.strip(),
        sphere_display_name.strip().lower().replace(" ", "_")
    )


def build_entry(row: dict) -> tuple:
    """Convert a CSV row dict into a Kairos JSON entry dict."""
    entry = {}

    for field_name, value in row.items():
        if field_name in EXCLUDED_FIELDS:
            continue
        if field_name not in FIELD_KEY_MAP:
            continue

        json_key = FIELD_KEY_MAP[field_name]
        parsed = parse_field(field_name, value)

        if field_name in OPTIONAL_FIELDS:
            if parsed is None or parsed == "" or parsed == [] or parsed is False:
                continue

        entry[json_key] = parsed

    # Normalize sphere field: replace display name with sphere_id
    if "sphere" in entry:
        sphere_display = entry["sphere"]
        entry["sphere"] = get_sphere_id(sphere_display)

    # Pull sphere_id for path resolution, then remove from output
    sphere_id = entry.pop("sphere_id", entry.get("sphere", "unknown"))

    # Always include an empty revision_history array
    if "revision_history" not in entry:
        entry["revision_history"] = []

    return entry, sphere_id


def write_entry(entry: dict, sphere_id: str) -> Path:
    """Write a single entry dict to its output JSON file."""
    entry_id = entry.get("id")
    if not entry_id:
        raise ValueError(
            f"Entry is missing an 'id' field: {entry.get('title', '[no title]')}"
        )

    output_path = OUTPUT_DIR / sphere_id / f"{entry_id}.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(entry, f, indent=2, ensure_ascii=False)

    return output_path


# ------------------------------------------------------------------ #
# Optional: Revision log merge
# ------------------------------------------------------------------ #

def merge_revision_log(revision_log_file: str = "kairos_revision_log.csv"):
    """
    Optional second pass: merge revision log entries into existing JSON files.
    Export the Revision Log table from Airtable separately as kairos_revision_log.csv
    and run this after the main export to embed revision history into each entry file.
    """
    if not os.path.exists(revision_log_file):
        print(f"  No revision log file at '{revision_log_file}' — skipping.")
        return

    revisions_by_entry = {}
    with open(revision_log_file, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            entry_id = row.get("Entry ID", "").strip()
            if not entry_id:
                continue
            if entry_id not in revisions_by_entry:
                revisions_by_entry[entry_id] = []
            revisions_by_entry[entry_id].append({
                "date": row.get("Date", "").strip(),
                "source_url": row.get("Source URL", "").strip(),
                "previous_status": row.get("Previous Status", "").strip(),
                "new_status": row.get("New Status", "").strip(),
                "note": row.get("Note", "").strip(),
            })

    merged = 0
    for entry_id, revisions in revisions_by_entry.items():
        matches = list(OUTPUT_DIR.glob(f"**/{entry_id}.json"))
        if not matches:
            print(f"  [WARN] Revision log references unknown entry: {entry_id}")
            continue
        filepath = matches[0]
        with open(filepath, "r", encoding="utf-8") as f:
            entry = json.load(f)
        entry["revision_history"] = revisions
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(entry, f, indent=2, ensure_ascii=False)
        merged += 1
        print(f"  [REV]  Merged {len(revisions)} revision(s) into {filepath}")

    print(f"  Revision log merge complete. Entries updated: {merged}")


# ------------------------------------------------------------------ #
# Main
# ------------------------------------------------------------------ #

def main():
    if not os.path.exists(INPUT_FILE):
        print(f"Error: '{INPUT_FILE}' not found in current directory.")
        print(f"Current directory: {os.getcwd()}")
        print("Export the 'Timeline Export' view from Airtable as CSV and")
        print(f"rename it to '{INPUT_FILE}' before running this script.")
        sys.exit(1)

    written = []
    skipped = []

    print(f"Reading {INPUT_FILE}...")
    with open(INPUT_FILE, newline="", encoding="utf-8-sig") as csvfile:
        reader = csv.DictReader(csvfile)

        for i, row in enumerate(reader, start=1):
            try:
                entry, sphere_id = build_entry(row)

                if not entry.get("id"):
                    print(
                        f"  [SKIP] Row {i}: No Entry ID — "
                        f"Title: '{row.get('Title', '[none]')}' — "
                        f"check Slug, Sphere, and Date Announced fields in Airtable."
                    )
                    skipped.append(row.get("Title", f"row_{i}"))
                    continue

                output_path = write_entry(entry, sphere_id)
                written.append(str(output_path))
                print(f"  [OK]   {output_path}")

            except Exception as e:
                title = row.get("Title", f"row_{i}")
                print(f"  [ERR]  Row {i} ('{title}'): {e}")
                skipped.append(title)

    print()
    print(f"Export complete.")
    print(f"  Files written : {len(written)}")
    print(f"  Rows skipped  : {len(skipped)}")

    if skipped:
        print()
        print("Skipped entries (review before committing):")
        for title in skipped:
            print(f"  - {title}")

    print()
    print("Running revision log merge...")
    merge_revision_log()

    print()
    print("Next steps:")
    print("  1. Spot-check ./data/ — dates should be YYYY-MM-DD strings,")
    print("     tags should be arrays, booleans should be true/false (not strings).")
    print("  2. git add data/")
    print("  3. git commit -m 'Weekly export: [YYYY-MM-DD]'")
    print("  4. git push origin main")


if __name__ == "__main__":
    main()
