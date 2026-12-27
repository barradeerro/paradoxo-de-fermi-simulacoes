"""Percolacao com viabilidade espacialmente correlacionada. z=40 na rede completa; fracao p viavel.
Viabilidade = campo gaussiano (nucleo gaussiano de largura ell, em unidades do alcance R) acima de um quantil."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.ndimage import gaussian_filter
n=400000; z=40; R=(3*z/(4*np.pi*n))**(1/3); G=128
print("R=%.4f da caixa; malha=%d"%(R,G))
def run(p,ell,seed):
    g=np.random.default_rng(seed); X=g.random((n,3))
    if ell==0: v=g.random(n)
    else:
        f=gaussian_filter(g.normal(size=(G,)*3),ell*R*G,mode='wrap'); v=f[tuple((X*G).astype(int).T)]
    X=X[v>=np.quantile(v,1-p)]; N=len(X)
    pr=cKDTree(X,boxsize=1).query_pairs(R,output_type='ndarray')
    _,l=connected_components(coo_matrix((np.ones(len(pr),bool),(pr[:,0],pr[:,1])),shape=(N,N)),directed=False)
    return np.bincount(l).max()/N
P=(.02,.04,.05,.06,.07,.08,.10,.15,.20)
print("maior aglomerado / sistemas viaveis (media de 8 sementes; desvio-padrao)")
for ell in (0,.5,1,2,4):
    print("ell=%.1fR "%ell+"  ".join("p=%.2f: %.2f(%.2f)"%(p,np.mean(v),np.std(v)) for p in P for v in [[run(p,ell,s) for s in range(8)]]))
print("densidade: 339 sistemas em 10 pc -> n=%.4f/pc3"%(339/(4/3*np.pi*1000)))
for nn in (.0809,.10):
    for pc in (.04,.10):
        zz=2.735/pc; r=(3*zz/(4*np.pi*nn))**(1/3); print("n=%.3f p_c=%.2f R=%.2f pc=%.1f al"%(nn,pc,r,r*3.2616))
    for ly in (5,10,15,20):
        zz=nn*4/3*np.pi*(ly/3.2616)**3; print("n=%.3f R=%d al z=%.2f pc=%.3f"%(nn,ly,zz,2.735/zz))
    r=(3*2.735/(4*np.pi*nn))**(1/3); print("alcance minimo com p=1: %.2f al"%(r*3.2616))
