"""Multipoint derivatives on a nonlinear path."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.linalg import solve
from scipy.optimize import root
from itertools import product
from pathlib import Path
alpha,gamma,beta=1.,.3,1.5
OUT=Path(__file__).resolve().parent
def calc(n):
    L=np.diag(np.r_[1.,np.full(n-2,2.),1.])-np.eye(n,k=1)-np.eye(n,k=-1)
    H=(alpha+gamma)*np.eye(n)+beta*L
    G=solve(H,np.eye(n),assume_a='pos')
    i=n//2
    def d2(j,k):return -gamma*G@(G[:,j]*G[:,k])
    def d3(j,k,l):
        return -gamma*G@(G[:,j]*G[:,k]*G[:,l]+d2(j,k)*G[:,l]+d2(j,l)*G[:,k]+d2(k,l)*G[:,j])
    out=np.array([[r,abs(G[i,i+2*r]),abs(d2(i-r,i+r)[i]),abs(d3(i-r,i,i+r)[i])] for r in range(1,16)])
    if n==81:
        B=alpha*np.eye(n)+beta*L
        def f(p):
            sol=root(lambda x:B@x+gamma*np.expm1(x)-p,G@p,jac=lambda x:B+np.diag(gamma*np.exp(x)),tol=1e-12)
            if np.linalg.norm(sol.fun,np.inf)>1e-10:raise RuntimeError(sol.message)
            return sol.x[i]
        for order,inds,exact in [(2,[i-2,i+2],d2(i-2,i+2)[i]),(3,[i-2,i,i+2],d3(i-2,i,i+2)[i])]:
            h=.002 if order==2 else .01
            val=0.
            for s in product([-1,1],repeat=order):
                p=np.zeros(n)
                for j,v in zip(inds,s):p[j]+=h*v
                val+=np.prod(s)*f(p)
            val/=(2*h)**order
            print('FD',order,exact,val,abs(val-exact)/abs(exact))
    return out
if __name__=='__main__':
    data=calc(81);other=calc(161)
    np.savetxt(OUT/'chain_results.csv',data,delimiter=',',header='r,order1,order2,order3',comments='')
    print('max relative change',np.max(np.abs(other[:,1:]-data[:,1:])/data[:,1:]))
    for k in range(1,4):print('slope',k,np.polyfit(2*data[4:,0],np.log(data[4:,k]),1)[0])
    q=(alpha+gamma+2*beta-np.sqrt((alpha+gamma)*(alpha+gamma+4*beta)))/(2*beta)
    print('log q',np.log(q))
    fig,ax=plt.subplots(figsize=(6.1,3.3),layout='constrained')
    for k,marker in enumerate(['o','s','^'],1):ax.semilogy(2*data[:,0],data[:,k],marker=marker,ms=3,label=f'Order {k}')
    ax.set_xlabel('Steiner length 2r');ax.set_ylabel('Absolute sensitivity');ax.grid(True,which='major',alpha=.25);ax.legend(frameon=False)
    fig.savefig(OUT/'chain_decay.pdf')
