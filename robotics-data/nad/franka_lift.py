"""Descriptive fixed-task comparison, not identification or counterfactual control."""
from itertools import combinations
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
p=Path(__file__).parent
d=pd.concat([pd.read_parquet(p/'parquet/franka'/f'{s}.parquet').assign(split=s) for s in ['train','test']])
cols=lambda pre:[f'{pre}{i}' for i in range(1,8)]
r=[]
traces={}
for (m,t),g in d.groupby(['payload','trajectory']):
    g=g.sort_values('timestamp').reset_index(drop=True)
    time=g.timestamp.to_numpy()
    a=g[cols('cmd_pos')].to_numpy()
    q=g[cols('pos')].to_numpy()
    qd=g[cols('vel')].to_numpy()
    tau=g[cols('tau')].to_numpy()
    td=g[cols('tau_d')].to_numpy()
    qm=g[cols('motor_pos')].to_numpy()
    i=np.argmin(np.diff(a[:,1]))+1
    assert a[i,1]<a[i-1,1]-.5
    tm=time-time[i]
    pre=(time>=2.0)&(time<2.5)
    hold=(tm>=.30)&(tm<=.50)
    motion=(tm>=-4.1)&(tm<=0)
    deg=180/np.pi
    r.append(dict(payload=m,trajectory=t,split=g.split.iloc[0],onset=time[i],**{f'pre_pos{j+1}':q[pre,j].mean() for j in range(7)},**{f'target{j+1}':a[hold,j].mean() for j in range(7)},pre_vel_max=np.max(abs(qd[pre]))*deg,hold_rms_deg=np.sqrt(np.mean((q[hold]-a[hold])**2))*deg,hold_max_deg=np.max(abs(q[hold]-a[hold]))*deg,hold_tau2=tau[hold,1].mean(),hold_tau_d2=td[hold,1].mean(),hold_taudiff2=(tau-td)[hold,1].mean(),hold_deflect2=(qm-q)[hold,1].mean()*deg,peak_tau2=np.max(abs(tau[motion,1]))))
    traces[(m,t)]=(tm,q,a,tau,td,(qm-q)*deg)
r=pd.DataFrame(r)
r.to_csv(p/'franka_lift_summary.csv',index=False)
for pre in ['pre_pos','target']:
    x=r[cols(pre)].to_numpy()*180/np.pi
    print(pre,'max pair diff deg',np.max(np.ptp(x,axis=0)), 'individual ranges',np.round(np.ptp(x,axis=0),3))
print('max initial |velocity| deg/s',r.pre_vel_max.max())
metrics=['hold_rms_deg','hold_max_deg','hold_tau2','hold_tau_d2','hold_taudiff2','hold_deflect2','peak_tau2']
print(r.groupby('payload')[metrics].agg(['min','median','max']).round(4).to_string())
print('cross-load holdout',r[r.split=='test'][['payload','trajectory']+metrics].round(4).to_string(index=False))
# Retain a diagnostic for exact duplicate recordings; exclude repeated raw data from aggregate.
for k,l in combinations(traces,2):
    if all(np.array_equal(a,b) for a,b in zip(traces[k],traces[l])):print('duplicate',k,l)
# Position references are step setpoints, not time varying trajectory. Plot all tests.
fig,axs=plt.subplots(4,1,figsize=(10,10),sharex=True)
for _,row in r[r.split=='test'].iterrows():
    tm,q,a,tau,td,dq=traces[(row.payload,row.trajectory)]
    use=(tm>=-4.3)&(tm<.6)
    t=tm[use]
    axs[0].plot(t,np.degrees(q[use,1]),label=row.payload)
    axs[1].plot(t,np.degrees(q[use,1]-a[use,1]))
    axs[2].plot(t,tau[use,1])
    axs[3].plot(t,dq[use,1])
axs[0].plot(t,np.degrees(a[use,1]),'k--',lw=1,label='setpoint (600g)')
axs[0].legend(ncol=3)
for ax,y in zip(axs,['Link joint 2 (deg)','Difference from logged setpoint (deg)','Measured torque (Nm)','Motor-link angle (deg)']):
    ax.set_ylabel(y);ax.axvline(0,color='k',alpha=.25);ax.axvspan(.30,.50,color='gray',alpha=.12);ax.grid(alpha=.2)
axs[3].set_xlabel('Time from logged lift setpoint update (s)')
fig.suptitle('NAD Franka: lift-and-hold, held-out records by load')
fig.tight_layout()
fig.savefig(p/'franka_lift_test.png',dpi=180)
