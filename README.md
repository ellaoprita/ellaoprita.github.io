# Ella Oprita | Data Governance & Data Quality

[View the portfolio](https://ellaoprita.github.io/#projects)

## Project walkthroughs

1. [Clinic Reporting Lab](https://ellaoprita.github.io/clinic-dashboard.html) · Rebuild clinic.sql in an empty SQLite database. Compare booking_raw with quality_checks and reporting. Of 1,862 rows, 82 are flagged and 1,780 remain. Review the reasons before counting attendance.
2. [Retail Catalogue Quality Review](https://ellaoprita.github.io/retail-review.html) · Open retail-quality.xlsx. Follow R101 through Catalogue, Supplier and Checks. Verify the number of matches before using XLOOKUP. Record the evidence needed in Issue Log.
3. [Release review](https://ellaoprita.github.io/release-review.html) · Reproduce the separate Q1 2026 audit below. Do not combine the two clinic samples.
4. [AI routing review](https://ellaoprita.github.io/ai-review.html) · Compare the expected and proposed teams in routing-tests.csv. Check the edit flag independently. Reject A04, A07 and A10. These are simulated outputs.


Can a clinic rely on its missed appointment rate? Three linked projects use a simulated Q1 2026 export. No employer or patient records are included.

**Finding** — 190 of 1,088 eligible export rows were marked missed. After screening, 166 of 1,046 eligible rows were missed. The change from 17.46% to 15.87% reflects a reporting decision. It does not show improvement in attendance.

## Explore the work

1. [SQL quality audit](audit.sql) · Compare the [source](appointments.csv) with the [exception queue](exceptions.csv). Find B0038 at lines 38 and 1201. Both describe the same visit. ROW_NUMBER numbers matching rows in export order. Keep the first and flag the second. Grouping by reference alone could hide conflicting outcomes.
2. [Stewardship and release plan](stewardship.md) · Follow B0001 from the missing site flag to an open ticket. Identify the owner, evidence needed and conditions for release. Read the AI review for a decision on automated routing.
3. [Performance reporting](rates.csv) · Open release-review.html in your browser and select West. Check 68 ÷ 353 × 100 = 19.26%. In Excel, filter the CSV to Checked and exclude All. Sum missed and eligible separately, then divide. A simple average gives small clinics equal weight.

## Reproduce

Download and extract the repository. Open a terminal in this directory. Run `py run.py` on Windows or `python3 run.py` on macOS/Linux with Python 3.10+ and SQLite 3.25+. No extra packages. The script regenerates the three CSV files from a fixed seed, overwriting local edits. It uses an in-memory database. Expect “Checks passed”. The website is a static snapshot. Refresh its figures manually if the sample changes.

## Limits

The generator deliberately repeats missed visits. A missing site can exclude a valid visit. The screened figure is provisional. The date comparison assumes valid ISO dates. Tests check the sample including uniqueness after screening. Conflicting records require investigation. No real clinic performance can be inferred.

Built with AI assistance for portfolio practice.
