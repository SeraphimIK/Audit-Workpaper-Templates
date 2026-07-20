# Audit Workpaper: Patch Management (Technical Control)

**Workpaper ID:** WP-T-001
**Control Area:** Vulnerability & Patch Management
**Control Type:** Technical
**Control Objective:** Critical and high-severity security patches are
applied to production servers within 30 days of release.

## Testing Procedure
1. Obtained the vulnerability scan report and patch management log for the
   current quarter.
2. Identified all critical/high vulnerabilities flagged during the period.
3. Compared the vulnerability disclosure date to the actual patch
   application date for each.
4. Calculated the number of days to remediation for each finding.

## Sample/Population
12 critical/high vulnerabilities identified across production servers
during the quarter.

## Evidence Obtained
Vulnerability scan reports (before/after), patch deployment logs, and
change management tickets.

## Results
8 of 12 vulnerabilities were remediated within the 30-day objective
(average 18 days). 4 of 12 exceeded 30 days, with one remediation taking
94 days due to a delayed change-management approval.

## Control Effectiveness Conclusion
**Partially Effective.** The patch management process functions for the
majority of findings, but there is no escalation mechanism for patches
stuck in the change-approval queue, allowing some critical vulnerabilities
to remain unremediated well past the target window.

## Recommendations
Implement an escalation path for any critical/high patch approval pending
more than 15 days, and track time-to-remediation as a monthly metric.

## Prepared By / Date
Seraphim Ikuomola / [Date]

## Reviewed By / Date
[Reviewer] / [Date]
