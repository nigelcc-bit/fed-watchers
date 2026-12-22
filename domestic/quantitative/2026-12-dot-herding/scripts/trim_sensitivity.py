"""Post-hoc robustness check requested after Cora's review (NOT a study result, NOT part of the pre-registration).
For every December SEP, drop the single year-ahead dot farthest from that meeting's median, then recompute the rate SD,
the rate/core ratio and the T1h-style regression. Reference implementation written by the research desk (not by the reviewer) and supplied with the follow-up prompt; pasted unchanged except that file paths now point at the
study's own files (data/, charts/) and the output goes to outputs/post_hoc_trim_sensitivity.csv.
Run from the study folder: python3 scripts/trim_sensitivity.py"""
import csv, statistics as st, numpy as np
def load(p): return list(csv.DictReader(l for l in open(p) if not l.startswith('#')))
agg=load('data/agg_dots.csv'); ind=load('data/sep_individual.csv'); cc={r['meeting']:r for r in load('charts/01-dispersion-vs-macro.csv')}
core={m:float(r['sd_core']) for m,r in cc.items()}; u={m:float(r['sd_u']) for m,r in cc.items()}
ms=sorted(core); res={}
for m in ms:
    y=str(int(m[:4])+1); v=[]
    if int(m[:4])<=2020: v=[float(r['ff']) for r in ind if r['meeting']==m and r['year']==y and r['ff'] not in ('','NA')]
    else:
        for r in agg:
            if r['meeting']==m and r['year']==y: v.extend([float(r['rate'])]*int(r['count']))
    med=st.median(v); far=max(v,key=lambda x:abs(x-med)); t=list(v); t.remove(far)
    res[m]=(len(v),st.stdev(v),st.stdev(t))
d='20261209'; rank=lambda vals,x:1+sum(1 for v in vals if v<x)
out=[]
for m in ms: out.append([m,res[m][0],round(res[m][1],4),round(res[m][2],4),round(res[m][2]/core[m],3) if core[m] else ''])
sd_t=rank([res[m][2] for m in ms if m!=d],res[d][2]); rt=rank([res[m][2]/core[m] for m in ms if m!=d],res[d][2]/core[d])
X=np.array([[core[m],u[m],1] for m in ms if m!=d]); preds={}
for idx,lab in [(1,'untrimmed'),(2,'trimmed')]:
    yv=np.array([res[m][idx] for m in ms if m!=d]); b,*_=np.linalg.lstsq(X,yv,rcond=None); preds[lab]=(float(np.array([core[d],u[d],1])@b),res[d][idx])
with open('outputs/post_hoc_trim_sensitivity.csv','w',newline='') as f:
    f.write('# POST-HOC, desk-derived (†), not a study result. Single dot farthest from the median dropped in every December. Source files: data/agg_dots.csv, data/sep_individual.csv, charts/01-dispersion-vs-macro.csv. Rate/core ratio uses the untrimmed core SD.\n')
    w=csv.writer(f); w.writerow(['meeting','n_dots','rate_sd','rate_sd_trimmed','ratio_trimmed']); w.writerows(out)
    w.writerow([]); w.writerow(['summary','trimmed_sd_rank_of_15',sd_t,'trimmed_ratio_rank_of_15',rt])
    w.writerow(['regression','untrimmed_pred_actual',round(preds['untrimmed'][0],3),round(preds['untrimmed'][1],3),'trimmed_pred_actual',round(preds['trimmed'][0],3),round(preds['trimmed'][1],3)])
print('trimmed SD rank',sd_t,'of 15; ratio rank',rt,'of 15; untrimmed',[round(x,3) for x in preds['untrimmed']],'trimmed',[round(x,3) for x in preds['trimmed']])
