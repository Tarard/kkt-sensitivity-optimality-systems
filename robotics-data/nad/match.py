import pandas as pd,numpy as np
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import roc_auc_score
D=pd.concat([pd.read_parquet(p).assign(split=p.stem) for p in Path('parquet/omx').glob('*.parquet')]);D=D[D.subset=='motor_condition'].copy();D['restricted']=D.task.str.endswith('degrade');D['payload']=D.task.str.contains('200g');D['error3']=D.goal_pos3-D.pos3;D['curr_abs']=abs(D.current3)
# compare trajectory physics with matching ONLY using measured q and velocity; also include command error to check current conditional on motion & command
features=[f'pos{i}' for i in range(1,5)]+[f'vel{i}' for i in range(1,5)]+['error3']
for payload in [False,True]:
 tr=D[(D.payload==payload)&~D.restricted&(D.split=='train')];te=D[(D.payload==payload)&D.restricted&(D.split=='test')];normtest=D[(D.payload==payload)&~D.restricted&(D.split=='test')];s=StandardScaler().fit(tr[features]);knn=NearestNeighbors(n_neighbors=5).fit(s.transform(tr[features]));
 print('\npayload',payload)
 for name,d in [('normal test',normtest),('restricted test',te)]:
  dist,ix=knn.kneighbors(s.transform(d[features]));base=tr.iloc[ix.reshape(-1)].current3.values.reshape(ix.shape).mean(axis=1);res=d.current3.values-base; t=dist.mean(axis=1)
  for th in [0.5,1.0,2.0]:
   sel=t<th;print(name,'dist<',th,'coverage',round(sel.mean(),3),'n',sel.sum(),'signed residual',np.mean(res[sel]).round(2),'absolute residual',np.mean(abs(res[sel])).round(2))
