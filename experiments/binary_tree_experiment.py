"""Fixed-terminal Steiner locality versus diverging inverse row sums."""
import json
from pathlib import Path
from collections import deque
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
mu=2.85; gamma=.01; q=4
kappa=1/(mu-2*np.sqrt(2)); L=mu+2*np.sqrt(2)
b=np.log1p(1/(2*kappa*q*L))
rminus=(mu-np.sqrt(mu**2-8))/4;rplus=(mu+np.sqrt(mu**2-8))/4
def neighbors(i,n):
    if i:yield (i-1)//2
    for k in (2*i+1,2*i+2):
        if k<n:yield k
def tau(n,J):
    def ancestors(i):
        a=[i]
        while i:i=(i-1)//2;a.append(i)
        return a
    ref=ancestors(J[0]); refset=set(ref); nodes={J[0]}
    for j in J[1:]:
        p=ancestors(j); lca=next(x for x in p if x in refset)
        nodes.update(p[:p.index(lca)+1]);nodes.update(ref[:ref.index(lca)+1])
    dist=np.full(n,-1,dtype=int);dq=deque(nodes)
    for i in nodes:dist[i]=0
    while dq:
        i=dq.popleft()
        for v in neighbors(i,n):
            if dist[v]<0:dist[v]=dist[i]+1;dq.append(v)
    return dist+len(nodes)-1
rows=[]
for h in range(3,14):
    n=2**(h+1)-1; child=np.arange(1,n); par=(child-1)//2
    A=sp.coo_matrix((np.ones(2*(n-1)),(np.r_[child,par],np.r_[par,child])),shape=(n,n)).tocsc()
    K=mu*sp.eye(n,format='csc')-A;solve=splu(K).solve
    root_sum=solve(np.ones(n))[0]
    def unit(j):u=np.zeros(n);u[j]=1;return u
    root_response=solve(unit(0));leaf_shell=float(root_response[2**h-1:].sum())
    assert leaf_shell>=rminus*(1-rminus/rplus)*(2*rminus)**h*(1-1e-10)
    js=(1,2,7); u,v,w=[solve(unit(j)) for j in js]
    uv=-gamma*solve(u*v);uw=-gamma*solve(u*w);vw=-gamma*solve(v*w)
    uvw=-gamma*solve(u*v*w+u*vw+v*uw+w*uv)
    weighted=[float(np.linalg.norm(np.exp(b*tau(n,J))*y)) for J,y in [(js[:1],u),(js[:2],uv),(js,uvw)]]
    rows.append([h,n,float(root_sum),leaf_shell,*weighted])
out=Path(__file__).parent
(out/'binary_tree_results.json').write_text(json.dumps({'mu':mu,'gamma':gamma,'certified_b':float(b),'rminus':float(rminus),'columns':['depth','nodes','root_inverse_row_sum','leaf_shell_sum','weighted_l2_order1','weighted_l2_order2','weighted_l2_order3'],'rows':rows},indent=2)+'\n')
fig,ax=plt.subplots(figsize=(6.3,3.8));a=np.array(rows);ax.semilogy(a[:,0],a[:,2],'o-',label='Inverse root row sum');ax.semilogy(a[:,0],a[:,3],'s--',label='Leaf shell sum')
for k in range(3):ax.semilogy(a[:,0],a[:,4+k],'.-',label=f'Weighted L2, order {k+1}')
ax.set(xlabel='Binary tree depth',ylabel='Norm or sum');ax.grid(True,alpha=.25);ax.legend(fontsize=8);fig.tight_layout();fig.savefig(out/'binary_tree.pdf');plt.close(fig)
print(json.dumps({'b':float(b),'rminus':float(rminus),'first':rows[0],'last':rows[-1]},indent=2))
