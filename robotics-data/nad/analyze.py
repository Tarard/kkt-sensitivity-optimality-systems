import pandas as pd,numpy as np
from pathlib import Path
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression,Ridge
from sklearn.metrics import roc_auc_score, balanced_accuracy_score
all_data={}
for plat in ['omx','so101','franka']:
 d=pd.concat([pd.read_parquet(p).assign(split=p.stem) for p in Path('parquet',plat).glob('*.parquet')],ignore_index=True);all_data[plat]=d
 keys=['split','trajectory']+([ 'subset','task'] if plat=='omx' else ['task','payload'] if plat=='so101' else ['payload']);print(plat,len(d),d.groupby(keys).ngroups)
d=all_data['omx']; m=d[d.subset=='motor_condition'].copy();m['restricted']=m.task.str.endswith('degrade');m['payload']=m.task.str.contains('200g');m['err3']=np.rad2deg(m.goal_pos3-m.pos3);m['I3']=m.current3.abs();m['pwmAbs3']=m.pwm3.abs()
agg=m.groupby(['task','restricted','payload','split','trajectory']).agg(n=('pos3','size'),t=('timestamp','max'),err=('err3',lambda x:np.mean(abs(x))),rms=('err3',lambda x:np.sqrt(np.mean(x*x))),i=('I3','mean'),i90=('I3',lambda x:np.quantile(x,.9)),pwm=('pwmAbs3','mean'),temp=('temp3','mean'),volts=('volts3','mean')).reset_index()
print('\nper-task trajectory statistics (mean over runs)')
print(agg.groupby(['task']).agg({'n':'mean','t':'mean','err':['mean','std'],'rms':'mean','i':['mean','std'],'i90':'mean','pwm':'mean','temp':'mean','volts':'mean'}).round(3).to_string())
print('\nheld-out authors test trajectories')
print(agg[agg.split=='test'].to_string(index=False))
print('\nleave payload out, train all 20 traces of other class, evaluate 20 independent traces. Estimate per-trajectory diagnosis, not online frame classification.')
for train_payload in [False,True]:
 tr=agg[agg.payload==train_payload]; te=agg[agg.payload!=train_payload]; print('train 200g?',train_payload)
 for features in [['err'],['i'],['err','i'],['err','i','pwm'],['err','i','pwm','temp','volts']]:
  model=make_pipeline(StandardScaler(), LogisticRegression(C=1)).fit(tr[features],tr.restricted)
  s=model.predict_proba(te[features])[:,1];print(features,'auc',round(roc_auc_score(te.restricted,s),3),'balacc',round(balanced_accuracy_score(te.restricted,s>=.5),3))
agg.to_csv('omx_condition_trajectory_summary.csv',index=False)
# show plausible duplicate trajectories nominal used in more than one subset
print('\nPotential reused normal trajectories: exact pos/current/timestamp check by task-subset')
for t in ['pick_place_empty','pick_place_object_200g']:
 for s in ['train','test','validation']:
  a=d[(d.subset=='motor_condition')&(d.task==t)&(d.split==s)].sort_values(['trajectory','timestamp'])
  b=d[(d.subset!='motor_condition')&(d.task==t)&(d.split==s)].sort_values(['trajectory','timestamp'])
  print(t,s,len(a),len(b),len(a)==len(b) and np.array_equal(a[['timestamp','pos3','current3']].values,b[['timestamp','pos3','current3']].values))
