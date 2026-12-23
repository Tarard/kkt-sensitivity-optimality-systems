// Reproducible checks for Gaussian smoothing of a QP solution map.
// Run: node experiments/gaussian_switching_curvature.js
// No dependencies; fixed quadrature, no random seeds.
"use strict";
const PI = Math.PI;
const phi = x => Math.exp(-x*x/2)/Math.sqrt(2*PI);
// Simpson integration of the normal density; no fitted CDF approximation.
function Phi(x) {
  if (x >= 9) return 1;
  if (x <= -9) return 0;
  let a = 0, b = Math.abs(x), N = 2048, h = (b-a)/N;
  let sum = phi(a)+phi(b);
  for (let i=1;i<N;i++) sum += (i%2 ? 4 : 2)*phi(a+i*h);
  return 0.5 + Math.sign(x)*sum*h/3;
}
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const unit=a=>a.map(x=>x/Math.hypot(...a));
const Q0=[[2/3,1/3],[1/3,2/3]];
const Q1=[[0,0],[0,1/2]];
const Q2=[[1/2,0],[0,0]];
const Q12=[[0,0],[0,0]];
function qp(p, both) {
  const x = Q0.map(row=>dot(row,p));
  if (both) {
    if (x[0]<=0 && x[1]<=0) return x;
    if (p[1]<=0 && p[0]+p[1]/2>=0) return [0,p[1]/2];
    if (p[0]<=0 && p[1]+p[0]/2>=0) return [p[0]/2,0];
    if (p[0]>=0 && p[1]>=0) return [0,0];
    throw Error("No valid active set");
  }
  return x[1]<=0 ? x : [p[0]/2,0];
}
function zero(){return Array.from({length:2},()=>Array.from({length:2},()=>[0,0]));}
function maxDiff(A,B){return Math.max(...A.flat(2).map((a,i)=>Math.abs(a-B.flat(2)[i])));}
function addFacet(T,Qminus,Qplus,n,t,p,sigma) {
  n=unit(n);
  const factor=phi(dot(n,p)/sigma)/sigma*(t ? Phi(dot(unit(t),p)/sigma):1);
  for(let i=0;i<2;i++) for(let j=0;j<2;j++) for(let k=0;k<2;k++)
    T[i][j][k]+=(Qplus[i][j]-Qminus[i][j])*n[k]*factor;
}
function exact(p,sigma,both) {
  const T=zero();
  if(!both) addFacet(T,Q0,Q2,[1,2],null,p,sigma);
  else {
    addFacet(T,Q0,Q1,[2,1],[1,-2],p,sigma);
    addFacet(T,Q0,Q2,[1,2],[-2,1],p,sigma);
    addFacet(T,Q1,Q12,[0,1],[1,0],p,sigma);
    addFacet(T,Q2,Q12,[1,0],[0,1],p,sigma);
  }
  return T;
}
// Direct quadrature of the score identity for the full optimization map;
// it does not use any facet formulas or smooth positive-part moments.
function numerical(p,sigma,both,step) {
  const T=zero(), N=Math.round(16/step), h=16/N;
  for(let a=0;a<N;a++){
    let z0=-8+(a+0.5)*h, w0=phi(z0);
    for(let b=0;b<N;b++){
      let z1=-8+(b+0.5)*h,z=[z0,z1],w=w0*phi(z1)*h*h/(sigma*sigma);
      let x=qp(p.map((v,k)=>v+sigma*z[k]),both);
      for(let i=0;i<2;i++) for(let j=0;j<2;j++) for(let k=0;k<2;k++)
        T[i][j][k]+=x[i]*(z[j]*z[k]-(j===k?1:0))*w;
    }
  }
  return T;
}
for(const [p,sigma,both] of [[[0,0],0.1,false],[[0.1,-0.03],0.12,true],[[0,0],0.12,true]]) {
  const T=exact(p,sigma,both), N=numerical(p,sigma,both,0.02), Nfine=numerical(p,sigma,both,0.01);
  const e=maxDiff(T,N), efine=maxDiff(T,Nfine);
  const name=both?"two constraints":"single constraint";
  console.log(JSON.stringify({name,p,sigma,analytic:T,quadrature_coarse_max_error:e,quadrature_fine_max_error:efine,quadrature_mixed_011:Nfine[0][1][1]}));
  if(efine>3e-4) throw Error("Quadrature disagreement");
}
// At the single switch, sigma * D^2 E[x*] is independent of sigma.
if(maxDiff(exact([0,0],0.1,false),exact([0,0],0.05,false).map(A=>A.map(row=>row.map(v=>v/2))))>1e-12)
  throw Error("Scaling identity failed");
console.log("All checks passed.");
