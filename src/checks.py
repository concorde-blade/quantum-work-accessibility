"""Check the distributed tables by distinct calculations, not by calling model.py."""
import csv
from pathlib import Path
from math import sin, pi, sqrt, log
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.special import jv
from scipy.optimize import brentq

root=Path(__file__).resolve().parents[1]
err={}; count={}


def read(name):
    with (root/'data'/(name+'.csv')).open() as handle:
        for record in csv.DictReader(handle): yield {k:float(v) for k,v in record.items()}


def test(key,x,tol=5e-11):
    val=float(np.max(np.abs(x)))
    if not np.isfinite(val) or val>tol: raise AssertionError((key,val,tol))
    err[key]=max(err.get(key,0.),val); count[key]=count.get(key,0)+1


def entropy(rho):
    p=np.linalg.eigvalsh(rho)
    p=p[p>0]
    return float(-p@np.log(p))


def work(rho,E):
    return float(np.diag(rho).real@E-np.linalg.eigvalsh(rho)[::-1]@np.sort(E))


def records():
    # Full matrix units, then posterior states and optimal energy permutations.
    D=np.diag([7,9,1])/17; J=np.eye(3)[[0,2,1]]; rho=np.diag([7,7,3])/17
    V=[sqrt(.75)*np.eye(3)+1j*r*.5*J for r in (-1.,1.)]
    for M in np.eye(9).reshape(9,3,3):
        test('common channel',.75*M+.25*J@M@J-sum(.5*v@M@v.conj().T for v in V))
    for key,p,states,gain in [('axial',.75,[D,J@D@J],'G_axial_witness'),
                                ('transverse',.5,[v@D@v.conj().T for v in V],'G_transverse_opt')]:
        test('common mean',p*states[0]+(1-p)*states[1]-rho)
        for state in states: test('common spectrum',np.linalg.eigvalsh(state)-np.linalg.eigvalsh(D))
        for row in read('reports'):
            a,b=row[key+'_1'],row[key+'_2']
            encoder=.5*np.array([[a,1-a],[b,1-b]])/np.array([p,1-p])
            test('stochastic encoder',encoder.sum(axis=0)-1)
            if np.min(encoder)<0: raise AssertionError('invalid encoder')
            msgs=[x*states[0]+(1-x)*states[1] for x in (a,b)]
            test('posterior mean',sum(msgs)/2-rho)
            test('budget',entropy(rho)-sum(map(entropy,msgs))/2-row['B'])
            test('energy sorting',sum(work(z,[0,1,1]) for z in msgs)/2-row[gain])


def spin():
    from functools import reduce
    def kron(*ops): return reduce(np.kron,ops)
    q=.25; s=2/3; f=np.array([[0.,1.],[0.,0.]])
    rows=list(read('prefix'))
    for L,t in ((6,.5),(7,1.25),(8,2.)):
        # Direct Hilbert space: no one-particle propagation, no shell formula.
        lowers=[kron(np.eye(2**j),f,np.eye(2**(L-1-j))) for j in range(L)]
        links=[a.T@b+b.T@a for a,b in zip(lowers,lowers[1:])]
        dist=kron(*([np.array([1-q,q])]*L))
        rho0=np.diag(dist)@(np.eye(2**L)+s*links[0]); G=sum(links)
        U=expm(-1j*t*G); rho=U@rho0@U.conj().T
        test('all occupation probabilities',np.diag(rho)-dist)
        E=np.array([j.bit_count() for j in range(2**L)])
        test('global invariance',work(rho,E)-work(rho0,E))
        for row in rows:
            if row['L']!=L: continue
            m=int(row['m']); d=2**m; c=2**(L-m)
            r=np.trace(rho.reshape(d,c,d,c),axis1=1,axis2=3)
            test('prefix ergotropy',work(r,E[:d])-row['W'])
            # Test the B-line upper bound directly using the matrices.
            tau=kron(*([np.array([1-q,q])]*m))
            rel=-entropy(r)-np.diag(r).real@np.log(tau)
            chi=np.sum(abs(r-np.diag(tau))**2/tau[None,:])
            test('free-energy inequality excess',max(0.,log(3)*work(r,E[:d])-rel,rel-np.log1p(chi)))


def walk():
    # Half-line Dirichlet images in a Bessel kernel vs finite sine propagation.
    for row in read('prefix'):
        L=int(row['L']); j=int(row['m']); t=row['t']
        if L<100: continue
        n=np.arange(1,j+1)[:,None]; k=np.array([1,2])[None,:]
        def line(x): return (-1j)**abs(x)*jv(abs(x),2*t)
        u=line(n-k)-line(n+k)
        xi=sqrt(max(0.,np.linalg.det(u.conj().T@u).real)) if j>1 else 0.
        test('Bessel / sine area',xi-row['xi'],2e-10)
    for row in read('speeds'):
        def ratio(v):
            a=np.arcsin(v/2)
            p=[quad(lambda k:4/pi*sin(k*j)**2,0,a)[0] for j in (1,2)]
            return 4*sqrt(p[0]*p[1])-3-row['fraction']
        test('velocity by integration',brentq(ratio,0.,2.)-row['v_uniform_XX'])
    for row in read('radii'):
        if not 3<=row['R10']<=row['R50']<=row['R90']<=row['L']: raise AssertionError('radii')
        test('fixed-region ordering excess',max([0.]+[row['w'+a]-row['w'+b] for a,b in [('3','8'),('8','16'),('16','32')]]))


def sparse_return_ingredients():
    # A single finite spectral factor only. Does NOT simulate the infinite construction.
    N=48; floor=.005; B=12.; t=420.; n=131072
    x=np.cos(np.pi*(np.arange(n)+.5)/n); phi=t*x-B*x**3
    P=floor+(1-floor)/N*(np.sin(N*phi/2)/np.sin(phi/2))**2
    test('Fejer pointwise excess',max(0.,np.max(abs(1-np.exp(1j*phi))**2*P)-4/N-4*floor))
    p=P/sum(P); v=np.exp(-1j*t*x); a=np.exp(-1j*B*x**3)
    cost=p@abs(v-a)**2
    test('one-factor L2 excess',max(0.,cost-(4/N+4*floor)/np.mean(P)))
    # Weighted Lanczos recurrence for multiplication by x, for illustration only.
    Q=np.zeros((n,26)); Q[:,0]=np.sqrt(p); links=[]
    for j in range(25):
        u=x*Q[:,j]; test('odd moments (symmetry)',Q[:,j]@u,1e-9)
        if j: u-=links[-1]*Q[:,j-1]
        links.append(np.linalg.norm(u)); Q[:,j+1]=u/links[-1]
    test('finite Jacobi orthogonality',Q.T@Q-np.eye(26),1e-9)
    print(f'Illustration only: single factor mass={np.mean(P):.7f}, L2 error={sqrt(cost):.7f}, min first 25 links={min(links):.7f}')

if __name__=='__main__':
    records(); spin(); walk(); sparse_return_ingredients()
    print('Maximum absolute residual or positive violation; n counts calls, not experiments.')
    for key in sorted(err):print(f'{key:32s} n={count[key]:4d}  max={err[key]:.4e}')
    print('PASS. Numerical diagnostics, not rigorous error bounds or a proof of any time limit.')
