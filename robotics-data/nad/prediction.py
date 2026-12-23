import pandas as pd,numpy as np
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge
D=pd.concat([pd.read_parquet(p).assign(split=p.stem) for p in Path('parquet/omx').glob('*.parquet')]);D=D[D.subset=='motor_condition'].copy();D['restricted']=D.task.str.endswith('degrade');D['payload']=D.task.str.contains('200g')
for h in [1,5,15,30]:
 rows=[]
 for (task,split,tr),g in D.groupby(['task','split','trajectory']):
  g=g.sort_values('timestamp').reset_index(drop=True);n=len(g)-h
  a=pd.DataFrame({'task':task,'split':split,'tr':tr,'restricted':g.restricted.iloc[0],'payload':g.payload.iloc[0], 'y':g.pos3.values[h:]-g.pos3.values[:n],'goal_base':g.goal_pos3.values[h:]-g.pos3.values[:n]})
  for j in range(1,5):
   for field in ['pos','vel','current']:
    a[field+str(j)]=g[field+str(j)].values[:n]
   a['err'+str(j)]=g['goal_pos'+str(j)].values[:n]-g['pos'+str(j)].values[:n];a['plan'+str(j)]=g['goal_pos'+str(j)].values[h:]-g['goal_pos'+str(j)].values[:n]
  rows.append(a)
 d=pd.concat(rows,ignore_index=True);feat=[c for c in d.columns if c.startswith(('pos','vel','err','plan'))];tr=d[(d.split=='train')&~d.restricted];test=d[d.split.isin(['test','validation'])].copy()
 for tag,f in [('kinematic',feat),('telemetry',feat+[f'current{j}' for j in range(1,5)])]:
  model=make_pipeline(StandardScaler(),Ridge(alpha=10)).fit(tr[f],tr.y);test[tag]=model.predict(test[f]);
  # adapt only affine residual using first 1 restricted train rollout per payload (not validation/test)
  adapt=d[(d.split=='train')&d.restricted&(d.tr=='001')].copy();adapt['r']=adapt.y-model.predict(adapt[f]);corr=make_pipeline(StandardScaler(),Ridge(alpha=100)).fit(adapt[f],adapt.r);test[tag+'_adapt']=test[tag]+corr.predict(test[f]);
 print('\nH',h,'approx s',h*.017)
 for label,s in test.groupby(['restricted','payload']):
  print(label, 'N',len(s),'persistence',round(np.rad2deg(np.mean(abs(s.y))),3),'cmd at horizon',round(np.rad2deg(np.mean(abs(s.y-s.goal_base))),3),end=' ')
  for q in ['kinematic','telemetry','kinematic_adapt','telemetry_adapt']: print(q,round(np.rad2deg(np.mean(abs(s.y-s[q]))),3),end=' ')
  print()
