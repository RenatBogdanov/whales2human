"""Frozen prior-URN-label conditional matched-risk-set contrast, not hazard model."""
import argparse, bisect, collections as C, csv, hashlib, itertools, math
from dataclasses import dataclass
from pathlib import Path
import openpyxl
SHA='eafc86ec9aa42ecdfee20407cf0fd3b76e8719639d92e3a7e447365044d7bd29'
DATES={'2014-04-16','2014-04-24','2014-04-29','2015-03-02','2015-03-19','2015-03-26','2015-03-31','2016-04-12'}
U=1_000_000

def us(x):
    try:
        f=float(x); return round(f*U) if math.isfinite(f) else None
    except (ValueError,TypeError): return None

@dataclass(frozen=True)
class Mark:
    row:int; date:str; tag:str; rec:str; role:object; time:int; noise:object; gaps:tuple; complete:bool; ident:object
    @property
    def end(self): return self.time+sum(self.gaps)

def read(path):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==SHA
    w=openpyxl.load_workbook(path,read_only=True,data_only=True)
    rr=w['allcodas'].iter_rows(values_only=True); h=next(rr); out=[]; lost=C.Counter(); broken=set()
    for no,row in enumerate(rr,2):
        a=dict(zip(h,row)); d=a.get('Date'); d=d.strftime('%Y-%m-%d') if hasattr(d,'strftime') else str(d)
        if d not in DATES: continue
        tag=a.get('Tag'); rec=a.get('REC'); time=us(a.get('TsTo')); role=a.get('Focal'); noise=a.get('URN')
        if not tag or not rec or time is None:
            lost['unplaced_scope_rows']+=1
            if tag and rec: broken.add((d,str(tag),str(rec)))
            continue
        n=a.get('nClicks'); gaps=(); complete=False
        if isinstance(n,int) and 2<=n<=41:
            gg=tuple(us(a.get(f'ICI{j}')) for j in range(1,n))
            if all(g is not None and g>0 for g in gg):
                gaps=gg; dur=us(a.get('Duration')); complete=dur is not None and abs(sum(gaps)-dur)<=2000
        out.append(Mark(no,d,str(tag),str(rec),role,time,noise,gaps,complete,a.get('IDN')))
    w.close(); return out,lost,broken

def flag(marks):
    bad={m.row for m in marks if not m.complete or m.role not in (0,1)}; onset=set(); collision=set(); focal=set()
    by_tag=C.defaultdict(list); by_rec=C.defaultdict(list); by_n=C.defaultdict(list)
    for m in marks:
        by_tag[m.date,m.tag].append(m)
        if m.complete:
            by_rec[m.date,m.tag,m.rec].append(m)
            if m.role==1: by_n[m.date,len(m.gaps)].append(m)
    for rr in by_tag.values():
        rr.sort(key=lambda m:(m.time,m.row))
        for a,b in zip(rr,rr[1:]):
            if b.time-a.time<2000: onset.update((a.row,b.row))
    for rr in by_rec.values():
        clicks=sorted((m.time+g,m.row) for m in rr for g in itertools.accumulate(m.gaps,initial=0))
        for i,(t,r) in enumerate(clicks):
            j=i+1
            while j<len(clicks) and clicks[j][0]-t<2000:
                if clicks[j][1]!=r: collision.update((r,clicks[j][1]))
                j+=1
    for rr in by_n.values():
        for a,b in itertools.combinations(rr,2):
            if a.tag!=b.tag and all(abs(x-y)<2000 for x,y in zip(a.gaps,b.gaps)): focal.update((a.row,b.row))
    return bad|onset|collision|focal,dict(invalid=len(bad),onset=len(onset),collision=len(collision),dual_focal=len(focal),union=len(bad|onset|collision|focal))

def count(ts,a,b):return bisect.bisect_left(ts,b)-bisect.bisect_left(ts,a)

def score(marks,broken):
    bad,flags=flag(marks); counts=C.Counter((m.date,m.tag) for m in marks if m.role in (0,1)); selected={d:sorted((-n,t) for (day,t),n in counts.items() if day==d)[0][1] for d in sorted({d for d,t in counts})}
    tags=C.defaultdict(list)
    for m in marks:
        if selected.get(m.date)==m.tag:tags[m.date,m.tag].append(m)
    gates=C.Counter(); by=C.defaultdict(list); onsets=C.defaultdict(list)
    for (date,tag),rr in tags.items():
        rr.sort(key=lambda m:(m.time,m.row)); gates['selected_rows']+=len(rr); focal=[i for i,m in enumerate(rr) if m.role==1]; gates['focal_starts']+=len(focal)
        for m in rr:
            if m.role==0 and m.row not in bad:onsets[date,tag,m.rec].append(m.time)
        for i,j in zip(focal,focal[1:]):
            a,b=rr[i],rr[j]; gates['consecutive']+=1
            if a.rec!=b.rec or (date,tag,a.rec) in broken:gates['rec']+=1;continue
            if a.row in bad or b.row in bad:gates['endpoints']+=1;continue
            if a.noise not in (0,1):gates['label']+=1;continue
            age=b.time-a.end
            if not 2400000<=age<=30000000:gates['age']+=1;continue
            if any(m.rec!=a.rec or m.row in bad for m in rr[i+1:j]):gates['interior']+=1;continue
            key=(date,tag,a.rec,int(a.noise));by[key].append((a,b,age));gates['eligible']+=1
    events=[]
    for key,rr in sorted(by.items()):
        ts=onsets[key[:3]]
        def feature(p,t):
            return (min(2,count(ts,max(p.end,t-10*U),t-2400000)),int(count(ts,t-1200000,t-200000)>0),int(count(ts,t-2400000,t-1400000)>0))
        for a,b,age in rr:
            ctx,actual,early=feature(a,b.time); controls=[]
            for c,d,length in rr:
                if d.row==b.row or length<=age+200000:continue
                cf,act,ear=feature(c,c.end+age)
                if cf==ctx:controls.append((d.row,act,ear))
            if not controls:gates['no_control']+=1;continue
            controls.sort(); k=len(controls); events.append((b.row,a.row,*key,age,ctx,actual,early,k,sum(c[1] for c in controls),sum(c[2] for c in controls),';'.join(str(c[0]) for c in controls)));gates['matched']+=1
    return selected,flags,gates,sorted(events)
HEADER=['target','previous','date','tag','rec','noise','age_us','context','actual','earlier','controls','actual_controls','earlier_controls','control_targets']

def summary(events):
    by=C.defaultdict(list)
    for r in events:by[r[2],r[5]].append(r)
    agg={}
    print('date label cases informative actual_excess earlier_excess control_uses')
    for key,rr in sorted(by.items()):
        a=sum(r[8]-r[11]/r[10] for r in rr)/len(rr); e=sum(r[9]-r[12]/r[10] for r in rr)/len(rr); inf=sum(r[8]*r[10]!=r[11] for r in rr)
        agg[key]=(len(rr),inf,a,e);print(*key,len(rr),inf,f'{a:.9f}',f'{e:.9f}',sum(r[10] for r in rr))
    dates=sorted({d for d,l in agg if (d,0) in agg and (d,1) in agg});shared=[d for d in dates if agg[d,0][1]>0 and agg[d,1][1]>0]
    print('BOTH LABEL DATES',dates,'BOTH INFORMATIVE',shared)
    info=[sum(agg[d,l][1] for d in dates) for l in (0,1)];print('informative shared-label cases',info)
    if dates:
        diffs=[agg[d,0][2]-agg[d,1][2] for d in dates];dec=[agg[d,0][3]-agg[d,1][3] for d in dates];D=sum(diffs)/len(dates);E=sum(dec)/len(dates);quiet=sum(agg[d,0][2] for d in dates)/len(dates)
        p=sum(sum(s*x for s,x in zip(sign,diffs))>=sum(diffs)-1e-12 for sign in itertools.product((-1,1),repeat=len(dates)))/2**len(dates)
        big=max(dates,key=lambda d:(agg[d,0][0]+agg[d,1][0],d));other=[x for d,x in zip(dates,diffs) if d!=big];omit=sum(other)/len(other) if other else float('nan')
        print('label0',quiet,'D',D,'earlier D',E,'descriptive sign-flip tail',p,'omit',big,omit,'positive dates',sum(x>0 for x in diffs),'/',len(dates))
        adequate=min(info)>=20 and len(shared)>=5;passed=quiet>0 and D>=.05 and D-E>=.05 and sum(x>0 for x in diffs)>len(dates)/2 and p<=.05 and omit>0
        print('VERDICT','ASSOCIATION ONLY' if adequate and passed else 'FAILED SCREEN' if adequate else 'INCONCLUSIVE')
    else:print('VERDICT INCONCLUSIVE')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('workbook');p.add_argument('--events',required=True);a=p.parse_args();marks,lost,broken=read(a.workbook);chosen,flags,gates,events=score(marks,broken)
    print('scope placed',len(marks),'unplaced',dict(lost),'broken groups',len(broken));print('tags',chosen);print('flags',flags);print('gates',dict(gates));summary(events)
    print('matched focal label codes by date', {d:sorted({str(m.ident) for m in marks if m.date==d and m.tag==chosen[d] and m.row in {e[0] for e in events}},key=str) for d in chosen});
    with open(a.events,'w',newline='') as f:w=csv.writer(f);w.writerow(HEADER);w.writerows(events)
