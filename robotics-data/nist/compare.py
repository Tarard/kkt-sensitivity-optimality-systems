import ast,glob
from pathlib import Path
import numpy as np,pandas as pd
def load_file(f):
    n=Path(f).with_suffix('.npy')
    if n.exists():return np.load(n)
    with open(f) as fp: X=np.array([sum(ast.literal_eval(line.strip()),[]) for line in fp])
    np.save(n,X)
    return X
def segments(X):
    moving=np.max(abs(X[:,13:19]),axis=1)>.05
    e=np.flatnonzero(np.diff(np.r_[False,moving,False])).reshape(-1,2)
    return [(i,j) for i,j in e if j-i>10 and i>=30 and j+30<len(X)]
def endpoints(X,i,j):return np.r_[X[i-25:i-5,1:7].mean(0),X[j+5:j+25,1:7].mean(0)]
f='half_16_1.csv'
X=load_file(f)
classes=[]
refs=[]
for i,j in segments(X)[:6]:
    classes.append(endpoints(X,i,j))
    refs.append(np.array([np.interp(np.linspace(0,1,201),np.linspace(0,1,j-i),x) for x in X[i:j,1:7].T]).T)
rows=[]
for f in sorted(glob.glob('half_*.csv')):
    X=load_file(f)
    for i,j in segments(X):
        ep=endpoints(X,i,j)
        ds=np.max(abs(np.array(classes)-ep),axis=1)
        k=np.argmin(ds)
        if ds[k]>.2:continue
        z=X[i:j]
        ref=np.array([np.interp(np.linspace(0,1,201),np.linspace(0,1,j-i),x) for x in z[:,1:7].T]).T
        err=z[:,7:13]-z[:,1:7]
        init_error=X[i-25:i-5,7:13].mean(0)-classes[k][:6]
        rows.append(dict(file=f,payload=f.split('_')[1],path=k+1,source_idx=i,duration=(j-i)*.008,endpoint_diff_deg=ds[k],phase_reference_maxdiff_deg=np.max(abs(ref-refs[k])),initial_actual_maxdiff_deg=np.max(abs(init_error)),rms_position_difference_deg=np.sqrt(np.mean(err**2)),peak_position_difference_deg=np.max(abs(err)),rms_current2=np.sqrt(np.mean(z[:,32]**2))))
r=pd.DataFrame(rows)
r.to_csv('matched_segments.csv',index=False)
print('matched segments per trial')
print(r.groupby(['file','path']).size().unstack())
print('by payload/path median across segments (descriptive; nested repeated runs)')
print(r.groupby(['path','payload'])[['duration','endpoint_diff_deg','phase_reference_maxdiff_deg','initial_actual_maxdiff_deg','rms_position_difference_deg','peak_position_difference_deg','rms_current2']].median().round(4).to_string())
print('max phase reference mismatch',r.phase_reference_maxdiff_deg.max())
print('max starting state joint angle discrepancy',r.initial_actual_maxdiff_deg.max())
print('max endpoint mismatch',r.endpoint_diff_deg.max())
