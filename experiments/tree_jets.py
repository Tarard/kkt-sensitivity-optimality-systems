"""All-fixed-order directional jets for the exponential chain residual."""
from functools import lru_cache
from pathlib import Path
import json
import numpy as np
from scipy.linalg import solve
from scipy.optimize import root
from math import factorial

@lru_cache(None)
def partitions(labels):
    if not labels:
        return ((),)
    x, *tail = labels
    out=[]
    for pi in partitions(tuple(tail)):
        out.append(((x,),)+pi)
        for k in range(len(pi)):
            out.append(pi[:k]+((x,)+pi[k],)+pi[k+1:])
    return tuple(out)

def directional_jet(G, directions, gamma=.3):
    """D^m x(0)[h_1,...,h_m] for F(x,p)=Bx+gamma*expm1(x)-p."""
    @lru_cache(None)
    def jet(I):
        if len(I)==1:
            return G@directions[I[0]]
        acc=np.zeros(G.shape[0])
        for pi in partitions(I):
            if len(pi)>1:
                acc+=np.prod([jet(tuple(sorted(block))) for block in pi],axis=0)
        return -gamma*(G@acc)
    return jet(tuple(range(len(directions))))

def run():
    n=41; gamma=.3
    L=np.diag(np.r_[1.,np.full(n-2,2.),1.])-np.eye(n,k=1)-np.eye(n,k=-1)
    B=np.eye(n)+1.5*L; K=B+gamma*np.eye(n)
    G=solve(K,np.eye(n),assume_a='pos')
    h=np.random.default_rng(42).uniform(-1,1,n); p=.1*h
    sol=root(lambda x:B@x+gamma*np.expm1(x)-p,G@p,jac=lambda x:B+np.diag(gamma*np.exp(x)),tol=1e-12)
    assert np.linalg.norm(sol.fun,np.inf)<1e-12
    approx=np.zeros(n); results=[]
    for m in range(1,7):
        exact=directional_jet(G,[h]*m)
        approx+=.1**m/factorial(m)*exact
        results.append([m,float(np.linalg.norm(sol.x-approx,np.inf))])
    assert results[-1][1]<results[0][1]*1e-4
    dist=np.abs(np.arange(n)[:,None]-np.arange(n)[None,:]); errors=[]
    exact=[directional_jet(G,[h]*m) for m in range(1,5)]
    for r in [1,2,4,8,12,20]:
        Gr=G*(dist<=r)
        errors.append([r,*[float(np.linalg.norm(exact[m-1]-directional_jet(Gr,[h]*m),np.inf)) for m in range(1,5)]])
    assert max(errors[-1][1:])<max(errors[0][1:])*1e-4
    out={'taylor_order_and_error':results,'truncated_inverse_radius_and_jet_errors_order_1_to_4':errors}
    Path(__file__).with_name('jet_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=='__main__': run()
