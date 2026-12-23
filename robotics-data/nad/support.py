import pandas as pd,numpy as np
from pathlib import Path
from scipy.spatial import cKDTree
D=pd.concat([pd.read_parquet(p).assign(split=p.stem) for p in Path('parquet/omx').glob('*.parquet')]);D=D[D.subset=='motor_condition'].copy();D['restricted']=D.task.str.endswith('degrade');D['payload']=D.task.str.contains('200g')
H=30; rows=[]
for (task,split,tr),g in D.groupby(['task','split','trajectory']):
 g=g.sort_values('timestamp').reset_index(drop=True);n=len(g)-H
 a=pd.DataFrame({'task':task,'split':split,'tr':tr,'restricted':g.restricted.iloc[0],'payload':g.payload.iloc[0], 'e':np.rad2deg(g.pos3.values[H:]-g.goal_pos3.values[H:]),'goal_delta':np.rad2deg(g.goal_pos3.values[H:]-g.pos3.values[:n]),'row':np.arange(n)})
 for j in range(1,5):
  a['q'+str(j)]=np.rad2deg(g['pos'+str(j)].values[:n]);a['v'+str(j)]=np.rad2deg(g['vel'+str(j)].values[:n]);
  for h in [0,10,20,30]:a[f'u{j}_{h}']=np.rad2deg(g['goal_pos'+str(j)].values[h:h+n]);
  a['i'+str(j)]=g['current'+str(j)].values[:n]
 rows.append(a)
d=pd.concat(rows,ignore_index=True);features=[f'q{j}' for j in range(1,5)]+[f'v{j}' for j in range(1,5)]+[f'u{j}_{h}' for j in range(1,5) for h in [0,10,20,30]]
train=d[d.split=='train']; test=d[d.split.isin(['validation','test'])].copy()
# thin queries to every 30 samples, so windows don't overlap (but still correlated within trajectory).
test=test[test.row%H==0].reset_index(drop=True)
print('test queries',len(test),'trajectories',test.groupby(['task','split','tr']).ngroups)
allout=[]
for qtol,vtol,utol in [(1,5,1),(2,10,2),(5,30,5),(10,60,10)]:
 scale=np.array([qtol]*4+[vtol]*4+[utol]*16)
 out=[]
 for p,te in test.groupby('payload'):
  # each trajectory contributes exactly one closest training window within tolerances.
  E=[]; DD=[]; modes=[]
  for (r,task,tr),g in train[train.payload==p].groupby(['restricted','task','tr']):
   dist,idx=cKDTree(g[features].values/scale).query(te[features].values/scale,p=np.inf); e=g.e.values[idx];E.append(np.where(dist<=1,e,np.nan));DD.append(dist);modes.append(r)
  E=np.array(E).T; DD=np.array(DD).T; modes=np.array(modes);nn=np.isfinite(E[:,~modes]).sum(1);nr=np.isfinite(E[:,modes]).sum(1);en=np.max(np.where(np.isfinite(E[:,~modes]),abs(E[:,~modes]),-np.inf),axis=1);er=np.max(np.where(np.isfinite(E[:,modes]),abs(E[:,modes]),-np.inf),axis=1)
  x=te[['payload','restricted','task','split','tr','row','e','goal_delta']].copy();x['q_tol']=qtol;x['v_tol']=vtol;x['u_tol']=utol;x['n_nom']=nn;x['n_res']=nr;x['max_nom']=en;x['max_res']=er;x['closest_nom']=DD[:,~modes].min(1);x['closest_res']=DD[:,modes].min(1);out.append(x)
 o=pd.concat(out);allout.append(o)
 for p,g in o.groupby('payload'):
  both=(g.n_nom>=3)&(g.n_res>=3); each=(g.n_nom>=1)&(g.n_res>=1); nom=(g.n_nom>=3); res=(g.n_res>=3);print('tol',qtol,vtol,utol,'payload',p,'N',len(g),'one each',each.sum(),'3nom',nom.sum(),'3res',res.sum(),'3each',both.sum(),'moving >5deg',sum(both&(abs(g.goal_delta)>5)))
  for tol in [1,2]:
   called=both&(g.max_nom<=tol)&(g.max_res<=tol);success=abs(g.e)<=tol
   print('  error tol',tol,'all matched within bound',called.sum(),'test success',sum(called&success),'test miss',sum(called&~success))
O=pd.concat(allout);O.to_csv('support_results.csv',index=False)
