"""Deterministic small numerical checks for Beyond KKT."""
import json
from pathlib import Path
from itertools import combinations
import numpy as np
from scipy.linalg import solve
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
rng = np.random.default_rng(20261223)

def check():
    n = 41
    L = np.diag(np.r_[1., np.full(n-2,2.),1.])-np.eye(n,k=1)-np.eye(n,k=-1)
    H = 1.3*np.eye(n)+1.5*L
    G = solve(H,np.eye(n),assume_a='pos')
    p = rng.normal(size=n)
    a = np.arange(0,n,2); b = np.arange(1,n,2)
    Haa,Hbb,Hab = H[np.ix_(a,a)],H[np.ix_(b,b)],H[np.ix_(a,b)]
    S = Haa-Hab@solve(Hbb,Hab.T,assume_a='pos')
    xa = solve(S,p[a]-Hab@solve(Hbb,p[b],assume_a='pos'),assume_a='pos')
    xb = solve(Hbb,p[b]-Hab.T@xa,assume_a='pos')
    x=np.zeros(n); x[a]=xa; x[b]=xb
    schur_err=float(np.max(abs(x-G@p)))
    assert schur_err<1e-12
    eig=np.linalg.eigvalsh(H); low,high=eig[0],eig[-1]
    R=np.eye(n)-H.T@H/high**2; rho=1-(low/high)**2
    Q=np.zeros_like(H); power=np.eye(n); poly=[]
    for k in range(81):
        Q+=power@H.T/high**2; power=power@R
        if k in [0,2,5,10,20,40,80]:
            err=np.linalg.norm(G-Q,2); bound=rho**(k+1)/low
            assert err<=bound+1e-12
            poly.append([k,float(err),float(bound)])
    E=np.eye(n)[[8,14,20,26,32]]; B=E@G
    U,s,Vt=np.linalg.svd(B,full_matrices=False)
    spectral=[]
    for k in range(len(s)+1):
        Bk=(U[:,:k]*s[:k])@Vt[:k,:]
        err=np.linalg.norm(B-Bk,2); target=s[k] if k<len(s) else 0.
        assert abs(err-target)<1e-12
        spectral.append([k,float(err),float(np.sum(s[k:]**2))])
    gamma=.3; sigma=.2; samples=200000
    xi=rng.standard_normal(samples); pnoise=sigma*xi
    xnoise=pnoise/(1+gamma)
    for _ in range(12):
        xnoise-=(xnoise+gamma*np.expm1(xnoise)-pnoise)/(1+gamma*np.exp(xnoise))
    assert np.max(abs(xnoise+gamma*np.expm1(xnoise)-pnoise))<1e-12
    d1=1/(1+gamma); d2=-gamma/(1+gamma)**3
    approx1=d1*pnoise; approx2=approx1+.5*d2*pnoise**2
    stochastic={"sample_count":samples,"sigma":sigma,"mean":float(xnoise.mean()),"predicted_second_order_mean":float(.5*d2*sigma**2),"mean_standard_error":float(xnoise.std()/np.sqrt(samples)),"linear_rmse":float(np.sqrt(np.mean((xnoise-approx1)**2))),"quadratic_rmse":float(np.sqrt(np.mean((xnoise-approx2)**2)))}
    assert stochastic['quadratic_rmse']<stochastic['linear_rmse']
    A=np.array([[1.],[2.]]); lam1=np.array([1.,0.]); lam2=np.array([0.,.5]); q=np.array([-2.])
    x1=-q-A.T@lam1; x2=-q-A.T@lam2
    assert np.allclose(x1,x2) and np.allclose(x1,1)
    xbad=-q-A.T@np.zeros(2)
    quotient={"lambda_1":lam1.tolist(),"lambda_2":lam2.tolist(),"reconstructed_x":float(x1[0]),"stationarity_only_violation":float(np.max(A@xbad-np.array([1.,2.])))}
    variance=s*s; D=float(.35*variance.sum()); lo,hi=0.,float(variance.max())
    for _ in range(90):
        theta=(lo+hi)/2
        if np.minimum(variance,theta).sum()>D: hi=theta
        else:lo=theta
    delta=np.minimum(variance,(lo+hi)/2)
    rate=float(.5*np.log2(variance/delta).sum())
    z=rng.standard_normal((samples,len(s)))*s
    gain=1-delta/variance
    zhat=z*gain+rng.standard_normal(z.shape)*np.sqrt(delta*gain)
    Dhat=float(np.mean(np.sum((z-zhat)**2,axis=1)))
    assert abs(Dhat/D-1)<.02
    information={"target_distortion":D,"measured_distortion":Dhat,"rate_bits":rate,"water_level":float((lo+hi)/2)}
    H2=np.array([[2.,.4],[.4,1.5]]); A2=np.array([[-1.,0.],[0.,-1.],[1.,1.]])
    b2=np.array([0.,0.,1.]); patterns=set(); maxres=0.
    for t in np.linspace(-2,3,101):
        rhs=np.array([t,.6]); candidates=[]
        for k in range(3):
            for I in combinations(range(3),k):
                C=A2[list(I)]; K=np.block([[H2,C.T],[C,np.zeros((k,k))]])
                sol=solve(K,np.r_[rhs,b2[list(I)]],assume_a='sym'); xx=sol[:2]; lam=sol[2:]
                if np.all(A2@xx<=b2+1e-10) and np.all(lam>=-1e-10):
                    candidates.append(xx);patterns.add(I)
                    maxres=max(maxres,float(np.linalg.norm(H2@xx-rhs+C.T@lam,np.inf)))
        assert candidates and all(np.allclose(candidates[0],c) for c in candidates)
    atlas={"parameter_samples":101,"active_sets":[list(t) for t in sorted(patterns)],"maximum_stationarity_residual":maxres}
    result={"seed":20261223,"recursive_max_error":schur_err,"local_inverse_polynomial":poly,"spectral":spectral,"stochastic":stochastic,"quotient":quotient,"information":information,"active_set_atlas":atlas}
    (OUT/'extended_results.json').write_text(json.dumps(result,indent=2)+'\n')
    fig,ax=plt.subplots(figsize=(6,3.3),layout='constrained')
    a=np.array(poly);ax.semilogy(a[:,0],a[:,1],'-o',label='Measured error');ax.semilogy(a[:,0],a[:,2],'--',label='Upper bound');ax.set(xlabel='Polynomial degree parameter k',ylabel='Operator norm error');ax.grid(alpha=.25);ax.legend(frameon=False);fig.savefig(OUT/'inverse_locality.pdf');plt.close(fig)
    fig,ax=plt.subplots(figsize=(6,3.3),layout='constrained')
    a=np.array(spectral);ax.plot(a[:,0],a[:,1],'-o',label='Worst-case error');ax.plot(a[:,0],np.sqrt(a[:,2]),'-s',label='Gaussian RMS error');ax.set(xlabel='Retained rank',ylabel='Error');ax.grid(alpha=.25);ax.legend(frameon=False);fig.savefig(OUT/'spectral.pdf');plt.close(fig)
    return result
if __name__=='__main__':
    print(json.dumps(check(),indent=2))
