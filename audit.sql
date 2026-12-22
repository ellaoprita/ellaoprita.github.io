-- SQLite. One row per export line. Keep raw data intact.
CREATE TEMP VIEW checks AS
WITH ranked AS (
 SELECT *, row_number() OVER (PARTITION BY booking,site,booked,visit,outcome ORDER BY line) AS copy_no
 FROM raw
)
SELECT *,
 CASE WHEN copy_no>1 THEN 'Q1 duplicate'
      WHEN site IS NULL OR trim(site)='' THEN 'Q2 missing site'
      WHEN outcome IS NULL OR outcome NOT IN ('Seen','Missed','Cancelled') THEN 'Q3 unknown outcome'
      WHEN booked>visit THEN 'Q4 date order'
      ELSE 'Pass' END AS decision
FROM ranked;

CREATE TEMP VIEW exceptions AS
SELECT line, booking, decision FROM checks WHERE decision <> 'Pass';

CREATE TEMP VIEW rates AS
WITH stages AS (
 SELECT 'Raw' AS stage,site,outcome FROM raw
 UNION ALL
 SELECT 'Checked',site,outcome FROM checks WHERE decision='Pass'
), counts AS (
 SELECT stage,coalesce(nullif(site,''),'Unknown') AS clinic,
 count(*) AS rows_n, sum(outcome='Missed') AS missed,
 sum(outcome IN ('Seen','Missed')) AS eligible
 FROM stages GROUP BY stage,site
 UNION ALL
 SELECT stage,'All',count(*),sum(outcome='Missed'),sum(outcome IN ('Seen','Missed'))
 FROM stages GROUP BY stage
)
SELECT *,round(100.0*missed/nullif(eligible,0),2) AS missed_pct FROM counts;
