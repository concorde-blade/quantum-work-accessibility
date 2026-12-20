"""Demonstrations for the theorems. All logs natural; gap and hopping are 1."""
from math import log1p, pi, asin, sin, sqrt, comb
import numpy as np
from scipy.optimize import brentq
from scipy.fft import dst

WT, M, R = 10/17, .4, .8
Q, S = .25, 2/3
A = 1-2*Q
WSTAR = Q*(S-A)


def f(r):
    return .5*((1+r)*log1p(r)+(1-r)*log1p(-r))


def reports(B):
    """Two binary protocols. Axial is a witness; transverse is optimal."""
    u = brentq(lambda x: WT*((f(M+x)+f(M-x))/2-f(M))-B,0.,R-M,xtol=2e-16)
    r = brentq(lambda x: WT*(f(x)-f(M))-B,M,R,xtol=2e-16)
    # First row = Pr(raw + | first message), second = Pr(raw + | second message).
    a1,a2 = [(1+z/R)/2 for z in (M+u,M-u)]
    v = sqrt((r-M)*(r+M)/(R*R-M*M))
    return u,r,a1,a2,(1+v)/2,(1-v)/2,WT*u/4,WT*(r-M)/2


def modes(L,t):
    """First two columns of an open chain propagator, via sine transform."""
    angle = pi*np.arange(1,L+1)/(L+1)
    a = sqrt(2/(L+1))*np.sin(angle[:,None]*np.array([1.,2.]))
    return dst(a*np.exp(-2j*t*np.cos(angle))[:,None],type=1,axis=0,norm='ortho')


def areas(L,t):
    a,b=modes(L,t).T
    det=np.cumsum(abs(a)**2)*np.cumsum(abs(b)**2)-abs(np.cumsum(a.conj()*b))**2
    det[0]=0.
    return np.sqrt(np.clip(det,0.,1.))


def capacities(L):
    values=np.zeros(L)
    for m in range(3,L+1):
        n=m-2
        values[m-1]=sum(min(comb(n,j),comb(n,j+1))*Q**j*(1-Q)**(n-j) for j in range(n))
    return values


def work(xi,cap):
    return Q*cap*np.maximum(0.,S*xi-A)


def ray(v):
    angle=asin(min(1.,max(0.,v/2)))
    f,g=[(2*angle-sin(2*j*angle)/j)/pi for j in (1,2)]
    return sqrt(max(0.,f*g))


def velocity(eta):
    return brentq(lambda v:S*ray(v)-A-eta*(S-A),0.,2.)
