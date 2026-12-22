# Release decision • Q1 clinic reporting

**Decision for this simulation** — Share provisional aggregates internally. Hold final sign-off pending review of 30 incomplete or inconsistent bookings and confirmation of 20 repeated lines. No patient information is used. All roles, deadlines and controls are illustrative.

## Field register

|Field|Definition and format|Accountable role|Control|
|---|---|---|---|
|line|Unique integer within an export|Integration lead|Keep for tracing|
|booking|Fictional booking reference, B plus four digits|Scheduling lead|Expect one booking per visit. Escalate conflicting versions|
|site|Service location, North, South or West|Scheduling lead|Require a value. Reference-list validation is future work|
|booked|Date the booking was made, ISO date|Scheduling lead|Cannot follow visit|
|visit|Scheduled service date, ISO date|Scheduling lead|Defines reporting quarter|
|outcome|Seen, Missed or Cancelled|Operations lead|Pending needs review|
|missed_pct|100 × Missed / (Seen + Missed)|Reporting lead|Blank if no eligible visits|

## Lineage and permissions

1. Scheduling exports appointments.csv. In a real workflow, restrict the original to authorised intake staff and keep a dated copy.
2. The analyst runs audit.sql against a controlled staging table. The first failing rule determines the queue. Rerun after correction to expose secondary issues.
3. Stewards receive only assigned exception references. They look up evidence in the source system and record the reason, reviewer, timestamp and before/after values in a restricted log.
4. Reporting receives checked aggregates only. The owner reconciles totals and approves a dated release. In rates.csv select one stage and either All or individual clinics to avoid double counting.

## Open queue and proposed response times

|Rule|Lines|Responsible team|Action and evidence for closure|
|---|---:|---|---|
|Q1|20|Integration team, same day|Compare export logs. Confirm a repeat and retain one copy. Escalate differing versions.|
|Q2|12|Scheduling, one working day|Verify location against the original roster. Never infer it from adjacent rows.|
|Q3|8|Operations, two working days|Obtain recorded attendance. Leave unresolved if evidence is missing.|
|Q4|10|Scheduling, one working day|Compare booking history with visit date. Investigate migration errors before changing either date.|

Escalate overdue issues to the operations lead. After source correction, rerun on a new export, check unique bookings and reconcile site totals. Require zero unexplained exceptions for final release.

### Example ticket • Q2 / B0001

Line 1 records a missed visit on 22 February without a clinic. This affects both the site breakdown and overall denominator. Status open. Scheduling must confirm the site. Closure requires a corrected source entry, a passing retest and a reviewer’s approval. Do not mark the visit as cancelled to clear the error.

## AI use review

Proposal — use an assistant to suggest a queue from a rule code. Keep deterministic routing for these four known rules. The mapping is simple and auditable. For any future pilot, limit inputs to synthetic issue descriptions, test incorrect and ambiguous cases, record model version and overrides, and require human approval. Stop the pilot if it invents a correction or exposes a restricted field. No model was deployed.
