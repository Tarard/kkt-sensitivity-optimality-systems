"""Locality of derivatives at a single active-set switch in a convex chain."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
n=101; s=n//2; gamma=.4; coupling=1.5
L=np.diag(np.r_[1., np.full(n-2,2.),1.])-np.diag(np.ones(n-1),1)-np.diag(np.ones(n-1),-1)
H=np.eye(n)+coupling*L
K=H+gamma*np.eye(n)
G=np.linalg.inv(K)
free=np.arange(n)!=s
B=np.zeros_like(G); B[np.ix_(free,free)]=np.linalg.inv(K[np.ix_(free,free)])
rank_one=G-np.outer(G[:,s],G[s,:])/G[s,s]
assert np.max(np.abs(B-rank_one))<1e-12

def jets(M,j):
    z1=M[:,j]; z2=-gamma*M@(z1*z1)
    z3=-gamma*M@(z1**3+3*z1*z2)
    return np.array([z1[j],z2[j],z3[j]])
rows=[]
for d in range(13):
    j=s+d
    values=np.abs(jets(G,j)-jets(B,j))
    rows.append([d,*map(float,values)])
rows=np.array(rows)
kappa=1/np.linalg.eigvalsh(K)[0]; Lnorm=np.linalg.norm(K,2); q=3
b=np.log1p(1/(2*kappa*q*Lnorm))
fit=[float(-np.polyfit(rows[1:9,0],np.log(rows[1:9,k]),1)[0]) for k in range(1,4)]
def solve(p,active):
    x=np.zeros(n); ids=np.flatnonzero(free) if active else np.arange(n)
    for _ in range(12):
        grad=H@x+gamma*np.expm1(x)-p
        J=H+np.diag(gamma*np.exp(x)); dx=np.linalg.solve(J[np.ix_(ids,ids)],grad[ids]); x[ids]-=dx
        if np.max(np.abs(dx))<1e-14:break
    return x
j=s+2; h=1e-3; e=np.eye(n)[:,j]
fd=[]
for active,M in [(False,G),(True,B)]:
    p1=solve(h*e,active); m1=solve(-h*e,active); p2=solve(2*h*e,active); m2=solve(-2*h*e,active)
    empirical=np.array([(p1[j]-m1[j])/(2*h),(p1[j]+m1[j])/h**2,(p2[j]-2*p1[j]+2*m1[j]-m2[j])/(2*h**3)])
    fd.append(float(np.max(np.abs(empirical-jets(M,j)))))
assert max(fd)<1e-5
out=Path(__file__).parent
(out/'branch_results.json').write_text(json.dumps({'model':'101-node strongly convex exponential chain, single bound x_s>=0','switch_node':s,'certified_free_branch_b':float(b),'fit_exponents_distance_1_to_8':fit,'finite_difference_max_abs_errors':fd,'distance_and_jet_jumps':rows.tolist()},indent=2)+'\n')
fig,ax=plt.subplots(figsize=(6.3,3.8))
for k in range(1,4):ax.semilogy(rows[:,0],np.maximum(rows[:,k],1e-19),'o-',label=f'Order {k}')
ax.set(xlabel='Distance to switched constraint',ylabel='Absolute local derivative jump');ax.grid(True,alpha=.25);ax.legend();fig.tight_layout();fig.savefig(out/'branch_decay.pdf');plt.close(fig)
print(json.dumps({'b_free':b,'fits':fit,'errors':fd,'rows':rows[[0,2,4,8]].tolist()},indent=2))
