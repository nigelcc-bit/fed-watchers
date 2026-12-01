"""Build the FOMC meeting list 1994-2026 from federalreserve.gov (fomchistorical<YEAR>.htm for 1994-2020,
fomccalendars.htm for 2021+). Scheduled = 'Meeting' without (unscheduled)/(cancelled); conference calls, unscheduled
meetings and the 2003-09-15 special session (no statement) are flagged scheduled=False. Pages are fetched to
data/raw/fomc_calendar/ (not committed); the CSV goes to data/raw/fomc_calendar/ and this study's data/."""
import os, shutil, subprocess
from pathlib import Path
STUDY = Path(__file__).resolve().parents[1]
REPO = STUDY.parents[2]
RAWD = REPO / "data" / "raw" / "fomc_calendar"
RAWD.mkdir(parents=True, exist_ok=True)
os.chdir(RAWD)
for y in range(1994, 2021):
    if not Path(f"h{y}.htm").exists():
        subprocess.run(["curl", "-s", "--http1.1", "-m", "60", "-o", f"h{y}.htm", f"https://www.federalreserve.gov/monetarypolicy/fomchistorical{y}.htm"], check=True)
if not Path("current.htm").exists():
    subprocess.run(["curl", "-s", "--http1.1", "-m", "60", "-o", "current.htm", "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"], check=True)
import re,html,datetime as dt,csv,collections,sys
MONS='January|February|March|April|May|June|July|August|September|October|November|December'
MON={m:i for i,m in enumerate(MONS.split('|'),1)}
ABB='Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec'
AB={m:i for i,m in enumerate(ABB.split('|'),1)}
abpat=re.compile(rf'^\s*({ABB})/({ABB})\s+(\d+)-(\d+)\s*(Meeting|Conference Call)\s*-\s*(\d{{4}})')
rows=[]
pat=re.compile(rf'^\s*({MONS})(?:/({MONS}))?\s+(\d+)(?:\s*-\s*(?:({MONS})\s+)?(\d+))?\s*(\((unscheduled|cancelled)\))?\s*(Meeting|Conference Call)\s*-\s*(\d{{4}})')
for y in range(1994,2021):
    s=html.unescape(re.sub(r'<[^>]+>','\n',open(f'h{y}.htm',errors='ignore').read()))
    for l in s.split('\n'):
        ma=abpat.match(l.strip())
        if ma:
            a1,a2,d1,d2,kind,yr=ma.groups()
            rows.append(dict(decision_date=dt.date(int(yr),AB[a2],int(d2)).isoformat(), label=l.strip(), kind=kind, flag='',
                             scheduled=(kind=='Meeting'), source=f'fomchistorical{y}.htm'))
            continue
        m=pat.match(l.strip())
        if not m: continue
        mon1,mon2,d1,mon3,d2,_,flag,kind,yr=m.groups()
        mon=MON[mon3 or mon2 or mon1]
        rows.append(dict(decision_date=dt.date(int(yr),mon,int(d2 or d1)).isoformat(), label=l.strip(), kind=kind, flag=flag or '',
                         scheduled=(kind=='Meeting' and not flag), source=f'fomchistorical{y}.htm'))
txt=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',open('current.htm',errors='ignore').read())))
for blk in re.finditer(r'(\d{4}) FOMC Meetings(.*?)(?=\d{4} FOMC Meetings|$)', txt):
    yr=int(blk.group(1))
    if yr<2021: continue
    for ma in re.finditer(rf'\b({ABB})/({ABB})\s+(\d+)-(\d+)', blk.group(2)):
        rows.append(dict(decision_date=dt.date(yr,AB[ma.group(2)],int(ma.group(4))).isoformat(), label=ma.group(0), kind='Meeting', flag='', scheduled=True, source='fomccalendars.htm'))
    for m in re.finditer(rf'(?<!Released )(?<!Released)\b({MONS})(?:/({MONS}))?\s+(\d+)(?:-(?:({MONS})\s+)?(\d+))?(\*)?\s*(\((?:unscheduled|notation vote|cancelled)\))?(?!,\s*\d{{4}})', blk.group(2)):
        mon1,mon2,d1,mon3,d2,star,flag=m.groups()
        pre=blk.group(2)[max(0,m.start()-12):m.start()]
        if 'Released' in pre: continue
        mon=MON[mon3 or mon2 or mon1]
        rows.append(dict(decision_date=dt.date(yr,mon,int(d2 or d1)).isoformat(), label=m.group(0).strip(), kind='Meeting',
                         flag=(flag or '').strip('()'), scheduled=not flag, source='fomccalendars.htm'))
for r in rows:
    if r['decision_date']=='2003-09-15':
        r['scheduled']=False; r['flag']='special session, no policy statement (decision on 2003-09-16)'
rows=[r for r in rows if r['decision_date']<'2027-01-01']
seen=set(); out=[]
for r in sorted(rows,key=lambda r:r['decision_date']):
    k=(r['decision_date'],r['kind'],r['flag'])
    if k in seen: continue
    seen.add(k); out.append(r)
with open('fomc_meetings_1994_2026.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
c=collections.Counter((r['decision_date'][:4], r['scheduled']) for r in out)
print({y:c[(y,True)] for y in sorted({r['decision_date'][:4] for r in out})})
print('unscheduled', sum(1 for r in out if not r['scheduled']))
print([ (r['decision_date'],r['label']) for r in out if r['decision_date']>='2025'])
shutil.copy('fomc_meetings_1994_2026.csv', STUDY / 'data' / 'fomc_meetings_1994_2026.csv')
