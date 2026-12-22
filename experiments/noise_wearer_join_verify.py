"""Independent XML/Decimal and distance-matrix replay of the amended plan."""
import collections as C, csv, datetime as dt, hashlib, itertools, re, sys, zipfile
from decimal import Decimal, InvalidOperation
from pathlib import Path
from xml.etree import ElementTree as ET
import numpy as np
BOOK=Path(sys.argv[1]); EXPECT=Path(sys.argv[2]); assert hashlib.sha256(BOOK.read_bytes()).hexdigest()=='eafc86ec9aa42ecdfee20407cf0fd3b76e8719639d92e3a7e447365044d7bd29'
S='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
days='2014-04-16 2014-04-24 2014-04-29 2015-03-02 2015-03-19 2015-03-26 2015-03-31 2016-04-12'.split()
def ticks(x):
    try:return int((Decimal(x)*1000000).to_integral_value())
    except (InvalidOperation,TypeError,ValueError):return None
with zipfile.ZipFile(BOOK) as z:
    strings=[''.join(t.text or '' for t in s.iter(S+'t')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    tree=ET.fromstring(z.read('xl/worksheets/sheet1.xml')); rows=tree.find(S+'sheetData')
    hdr={}; marks={}; broken=set(); lost=0
    for rr in rows:
        row=int(rr.attrib['r']); cells={}
        for c in rr.findall(S+'c'):
            col=re.match('[A-Z]+',c.attrib['r']).group(); v=c.findtext(S+'v')
            if v is not None:cells[col]=strings[int(v)] if c.attrib.get('t')=='s' else v
        if row==1:hdr=cells;continue
        a={hdr[k]:v for k,v in cells.items() if k in hdr}
        try:day=str(dt.date(1899,12,30)+dt.timedelta(days=int(Decimal(a['Date']))))
        except (KeyError,ValueError,InvalidOperation):continue
        if day not in days:continue
        tag=a.get('Tag');rec=a.get('REC');ts=ticks(a.get('TsTo'));role=a.get('Focal');noise=a.get('URN')
        if not tag or not rec or ts is None:
            lost+=1
            if tag and rec:broken.add((day,tag,rec))
            continue
        try:n=int(Decimal(a['nClicks']))
        except (KeyError,ValueError,InvalidOperation):n=0
        gaps=tuple(ticks(a.get('ICI'+str(i))) for i in range(1,n)) if 2<=n<=41 else ()
        valid=bool(gaps) and all(g is not None and g>0 for g in gaps) and ticks(a.get('Duration')) is not None and abs(sum(gaps)-ticks(a.get('Duration')))<=2000
        marks[row]=(day,tag,rec,role,noise,ts,gaps,valid)
# Cross-check starts and click collisions with matrix rather than sweep.
bytag=C.defaultdict(list); byrec=C.defaultdict(list); fgroups=C.defaultdict(list);invalid=set();onset=set();coll=set();dual=set()
for row,(d,t,r,role,noise,ts,g,valid) in marks.items():
    bytag[d,t].append(row)
    if not valid or role not in ('0','1'):invalid.add(row)
    if valid:
        byrec[d,t,r].append(row)
        if role=='1':fgroups[d,len(g)].append(row)
for ids in bytag.values():
    ts=np.array([marks[i][5] for i in ids]);adj=(np.abs(ts[:,None]-ts[None,:])<2000);np.fill_diagonal(adj,False);onset.update(i for i,yes in zip(ids,adj.any(axis=0)) if yes)
for ids in byrec.values():
    clicks=[(r,marks[r][5]+s) for r in ids for s in itertools.accumulate(marks[r][6],initial=0)]
    ids2=np.array([i for i,t in clicks]);ts=np.array([t for i,t in clicks]);
    # Chunk to bound memory, all marks retained.
    for i in range(0,len(ts),256):
        adj=(np.abs(ts[i:i+256,None]-ts[None,:])<2000)&(ids2[i:i+256,None]!=ids2[None,:]);coll.update(ids2[i:i+256][adj.any(axis=1)].tolist())
for ids in fgroups.values():
    g=np.array([marks[i][6] for i in ids]);t=np.array([marks[i][1] for i in ids]);adj=(np.abs(g[:,None,:]-g[None,:,:]).max(axis=2)<2000)&(t[:,None]!=t[None,:]);dual.update(i for i,yes in zip(ids,adj.any(axis=0)) if yes)
bad=invalid|onset|coll|dual
assert (len(marks),lost,len(broken),len(invalid),len(onset),len(coll),len(dual),len(bad))==(3140,0,0,26,10,332,90,443)
chosen={d:min(((-sum(marks[i][3] in ('0','1') for i in ids),t) for (day,t),ids in bytag.items() if d==day))[1] for d in days}
ints=C.defaultdict(list); onsets=C.defaultdict(list);gates=C.Counter()
for d,t in chosen.items():
    ordered=sorted(bytag[d,t],key=lambda i:(marks[i][5],i)); foc=[i for i in ordered if marks[i][3]=='1'];gates['selected']+=len(ordered);gates['focal']+=len(foc)
    for i in ordered:
        if marks[i][3]=='0' and i not in bad:onsets[d,t,marks[i][2]].append(marks[i][5])
    for a,b in zip(foc,foc[1:]):
        x,y=marks[a],marks[b];gates['consecutive']+=1
        if x[2]!=y[2] or (d,t,x[2]) in broken:gates['rec']+=1;continue
        if a in bad or b in bad:gates['endpoints']+=1;continue
        if x[4] not in ('0','1'):gates['label']+=1;continue
        end=x[5]+sum(x[6]); age=y[5]-end
        if not 2400000<=age<=30000000:gates['age']+=1;continue
        i,j=ordered.index(a),ordered.index(b)
        if any(marks[k][2]!=x[2] or k in bad for k in ordered[i+1:j]):gates['interior']+=1;continue
        ints[d,t,x[2],int(x[4])].append((a,b,end,age));gates['eligible']+=1
assert dict(gates)=={'selected':2604,'focal':1002,'consecutive':994,'rec':84,'endpoints':195,'age':73,'interior':12,'eligible':630},gates
records={}
for key,arr in ints.items():
    starts=onsets[key[:3]]
    def stat(end,instant):
        rel=[instant-v for v in starts]
        # [t-lo,t-hi) means hi < age <= lo; lower bound also clipped at end.
        ctx=min(2,sum(2400000<r<=min(10000000,instant-end) for r in rel)); actual=int(any(200000<r<=1200000 for r in rel)); earlier=int(any(1400000<r<=2400000 for r in rel));return ctx,actual,earlier
    for a,b,end,age in arr:
        ctx,act,ear=stat(end,end+age);ctl=[]
        for c,h,ce,cl in arr:
            if cl>age+200000:
                x,y,z=stat(ce,ce+age)
                if x==ctx:ctl.append((h,y,z))
        if ctl: records[b]=[a,*key,age,ctx,act,ear,len(ctl),sum(x[1] for x in ctl),sum(x[2] for x in ctl),';'.join(str(x[0]) for x in sorted(ctl))]
assert len(records)==491
with EXPECT.open(newline='') as f:
    rows_csv=list(csv.reader(f));head=rows_csv.pop(0)
expected={int(r[0]):r[1:] for r in rows_csv}
assert set(records)==set(expected)
age_errors=[]
for k,v in records.items():
    a,b=list(map(str,v)),expected[k]
    age_errors.append(abs(int(a[5])-int(b[5])))
    assert a[:5]+a[6:]==b[:5]+b[6:],(k,a,b)
assert max(age_errors)<=2
print("age rounding discrepancy: max microseconds",max(age_errors),"nonzero cases",sum(x!=0 for x in age_errors))
# Independent aggregation by exact rational arithmetic.
from fractions import Fraction
by=C.defaultdict(list)
for v in records.values():
    a,d,t,r,l,age,ctx,actual,earlier,k,ac,ec,ct=v
    by[d,l].append((Fraction(actual)-Fraction(ac,k),Fraction(earlier)-Fraction(ec,k)))
means={key:(sum(a for a,e in v)/len(v),sum(e for a,e in v)/len(v),sum(a!=0 for a,e in v)) for key,v in by.items()}
shared=[d for d in days if (d,0) in means and (d,1) in means]; diffs=[means[d,0][0]-means[d,1][0] for d in shared];dec=[means[d,0][1]-means[d,1][1] for d in shared]
tail=sum(sum(s*x for s,x in zip(sign,diffs))>=sum(diffs) for sign in itertools.product((-1,1),repeat=len(shared)))
print('Verified all 491 case and control locators/features; 630 eligible, flags',len(bad),'control uses',sum(v[9] for v in records.values()))
print('D',float(sum(diffs)/len(diffs)),'decoy D',float(sum(dec)/len(dec)),'descriptive sign-flip tail',tail,'/',2**len(shared),'positive',sum(x>0 for x in diffs))
