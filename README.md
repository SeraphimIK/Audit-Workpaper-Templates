# Audit Workpaper Templates

A standardized audit workpaper template plus a script to generate new,
pre-formatted workpapers on demand. Includes three completed sample
workpapers, one each for an administrative, technical, and physical
control, showing the full documentation cycle: objective, test procedure,
evidence, results, control effectiveness conclusion, and recommendations.

## Project structure
```
Audit-Workpaper-Templates/
├── README.md
├── templates/
│   └── workpaper_template.md
├── samples/
│   ├── Sample_Administrative_Control_Workpaper.md
│   ├── Sample_Technical_Control_Workpaper.md
│   └── Sample_Physical_Control_Workpaper.md
└── src/
    └── generate_workpaper.py
```

## Sample workpapers included
- **Administrative:** Access request & approval process, partially effective, 3 of 10 sampled requests lacked documented approval
- **Technical:** Patch management, partially effective, 4 of 12 critical patches exceeded the 30-day remediation window
- **Physical:** Server room badge access, effective, no unauthorized access identified in a full 30-day population test

## Generating a new workpaper
```bash
python src/generate_workpaper.py "Control Area Name" Administrative
```
Creates a new dated workpaper file in `samples/` pre-filled with the
control area, type, and a unique workpaper ID, ready to complete.

## Why this format
Every workpaper follows the same structure regardless of control type
(objective, procedure, sample, evidence, results, conclusion,
recommendation, prepared/reviewed sign-off), which is how audit findings
stay consistent and defensible across a team.
