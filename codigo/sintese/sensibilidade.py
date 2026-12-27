"""Sintese: sensibilidade global do criterio de persistencia (ciclos 5 e 6), por amostragem log-uniforme.
AS FAIXAS SAO ARBITRARIAS: a fracao de casos positivos NAO e probabilidade. Serve para ordenar parametros."""
import numpy as np
rng=np.random.default_rng(20261221); N=400000
R=dict(alcance=(5,20),viavel=(1e-3,1),vida=(1e3,1e7),falha=(1e3,1e8),lancamento=(1e2,1e5))
nm=list(R)
def f(u,modo):
    v={k:np.exp(np.log(R[k][0])+u[:,i]*np.log(R[k][1]/R[k][0])) for i,k in enumerate(nm)}
    r=v['alcance']/3.2616; vr=40e-6*0.99957; n=.0809*v['viavel']; z=n*4/3*np.pi*r**3; te=1/(n*np.pi*r*r*vr)
    T=v['falha']*(1-np.exp(-v['vida']/v['falha']))        # tempo util medio
    zz=np.log([.03,.1,.3,1,2,2.735]); th={'esg':[1.1,1.65,2.5,3,1.1,.2],'rec':[.92,.93,.93,.22,.1,.02]}[modo]
    need=np.where(z<2.735,np.interp(np.log(z),zz,th)*te,0)+5*v['lancamento']
    return (T>need).astype(float),z,v
for modo in('esg','rec'):
    A,B=rng.random((N,5)),rng.random((N,5)); a,z,v=f(A,modo); b,_,_=f(B,modo); V=a.var()
    print(modo,"fracao positiva (depende das faixas): %.3f"%a.mean())
    for i,k in enumerate(nm):
        C=A.copy(); C[:,i]=B[:,i]; c=f(C,modo)[0]
        print("  %-10s S1=%.2f ST=%.2f"%(k,(b*(c-a)).mean()/V,((a-c)**2).mean()/2/V))
# checagem contra as simulacoes do ciclo 6 (falha total)
ok=tot=0
for l in open('../c6/tot.txt'):
    p,q=l.split('|')[:2]; p=list(map(float,p.split())); cr=float(q.split()[0]); T=(1-np.exp(-p[10]*p[1]))/p[10]; th={.1:1.65,.3:2.5}[p[0]]; te={.1:1.25,.3:1.7}[p[0]]
    for nome,lim in(('fixo',th),('ajustado',te)): 
        pass
    tot+=1; ok+=((T>te)==(cr>=.5))
print("criterio tempo util > 1.25 (z=.1) / 1.7 (z=.3) te acerta %d de %d simulacoes do ciclo 6"%(ok,tot))
# prob. de nao visita em regime estacionario: P=exp(-H*X/Tl_ef), X=1-Tl/Ts (formula de Carroll-Nellenback)
print("H=1 Myr:"); 
for te in (1e5,1e6,5e6):
    for x in (1.1,2,5): X=1-1/x; print("  te=%.0e vida=%.1f te: X=%.2f P(sem visita em 1 Myr)=%.3f"%(te,x,X,np.exp(-1e6*X/te)))
