"""
Audit Workpaper Generator
--------------------------
Generates a new blank audit workpaper from the standard template, named
and dated automatically, so each control test starts from a consistent
format.

Usage:
    python src/generate_workpaper.py "Vendor Access Review" Administrative
"""

import os
import sys
from datetime import date

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE_FILE = os.path.join(BASE_DIR, "templates", "workpaper_template.md")
OUTPUT_DIR = os.path.join(BASE_DIR, "samples")


def generate(control_area, control_type):
    with open(TEMPLATE_FILE, encoding="utf-8") as f:
        template = f.read()

    today = date.today().isoformat()
    slug = control_area.replace(" ", "_")
    workpaper_id = f"WP-{control_type[0].upper()}-{today}"

    filled = template.replace(
        "**Workpaper ID:**", f"**Workpaper ID:** {workpaper_id}"
    ).replace(
        "**Control Area:**", f"**Control Area:** {control_area}"
    ).replace(
        "**Control Type:** (Administrative / Technical / Physical)",
        f"**Control Type:** {control_type}"
    )

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, f"Workpaper_{slug}_{today}.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(filled)

    print(f"New workpaper created: {out_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print('Usage: python src/generate_workpaper.py "<Control Area>" <Administrative|Technical|Physical>')
        sys.exit(1)
    generate(sys.argv[1], sys.argv[2])
