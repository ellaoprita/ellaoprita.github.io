"""Rebuild the fictional export and reports with Python 3 and SQLite."""
import csv, sqlite3, random
from datetime import date, timedelta
from pathlib import Path
base=Path(__file__).resolve().parent
def save(name,headers,rows):
    with (base/name).open('w',newline='',encoding='utf8') as f:
        writer=csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)

def sample():
    rng=random.Random(44)
    rows=[]
    for i in range(1,1201):
        site=['North','South','West'][i%3]
        visit=date(2026,1,1)+timedelta(days=rng.randrange(90))
        booked=visit-timedelta(days=rng.randrange(35))
        outcome=rng.choice(['Seen']*15+['Cancelled']*2+['Missed']*3)
        if i<=12: site=''
        elif i<=20: outcome='Pending'
        elif i<=30: booked=visit+timedelta(days=2)
        rows.append([i,f'B{i:04}',site,str(booked),str(visit),outcome])
    # Simulate a partial re-export of missed visits.
    for row in [r for r in rows[30:] if r[-1]=='Missed'][:20]:
        rows.append([len(rows)+1]+row[1:])
    return rows

db=sqlite3.connect(':memory:')
db.execute('CREATE TABLE raw(line INTEGER PRIMARY KEY, booking TEXT,site TEXT,booked TEXT,visit TEXT,outcome TEXT)')
rows=sample()
save('appointments.csv',['line','booking','site','booked','visit','outcome'],rows)
db.executemany('INSERT INTO raw VALUES(?,?,?,?,?,?)',rows)
db.executescript((base/'audit.sql').read_text())
for name in ['exceptions','rates']:
    cur=db.execute('SELECT * FROM '+name+' ORDER BY 1,2')
    result=cur.fetchall()
    save(name+'.csv',[col[0] for col in cur.description],result)
    if name=='rates': print(*result,sep='\n')
def query(sql):
    return db.execute(sql).fetchall()
assert query("SELECT decision,count(*) FROM checks GROUP BY decision ORDER BY decision")==[
 ('Pass',1170),('Q1 duplicate',20),('Q2 missing site',12),('Q3 unknown outcome',8),('Q4 date order',10)]
assert query("SELECT count(distinct booking) FROM checks WHERE decision='Pass'")==[(1170,)]
assert query("SELECT count(*) FROM exceptions")==[(50,)]
assert query("SELECT count(*) FROM rates WHERE eligible>rows_n OR missed>eligible")==[(0,)]
assert query("SELECT sum(eligible),sum(missed) FROM rates WHERE stage='Checked' AND clinic!='All'")==query("SELECT eligible,missed FROM rates WHERE stage='Checked' AND clinic='All'")
print('Checks passed')
