"""Generate all numerical tables from the formulas in the manuscript."""
from pathlib import Path
import csv
import numpy as np
from model import reports,areas,capacities,work,velocity,WSTAR
ROOT=Path(__file__).resolve().parents[1]


def save(filename,header,rows):
    with (ROOT/'data'/filename).open('w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f,lineterminator='\n'); writer.writerow(header.split())
        for row in rows:
            writer.writerow([x if isinstance(x,(int,str)) else f'{x:.15g}' for x in row])


def tests():
    for L,t in ((6,.5),(7,1.25),(8,2.),(12,3.),(100,28.),(420,160.)):
        xi=areas(L,t); cap=capacities(L); w=work(xi,cap)
        for j in range(L):
            yield L,t,j+1,xi[j],cap[j],w[j],w[j]/WSTAR


def radii():
    L=256; cap=capacities(L)
    for t in np.linspace(0,80,321):
        w=work(areas(L,t),cap)/WSTAR
        radii=[int(np.flatnonzero(w>=e)[0])+1 for e in (.1,.5,.9)]
        yield L,t,w[2],w[7],w[15],w[31],*radii


def comparison(B):
    x=reports(B)
    return (B,*x,x[-2]/x[-1])

if __name__=='__main__':
    save('reports.csv','B u r axial_1 axial_2 transverse_1 transverse_2 G_axial_witness G_transverse_opt ratio',
         (comparison(b) for b in np.geomspace(1e-7,1e-2,121)))
    save('prefix.csv','L t m xi capacity W W_over_Wstar',tests())
    save('radii.csv','L t w3 w8 w16 w32 R10 R50 R90',radii())
    save('speeds.csv','fraction v_uniform_XX',((x,velocity(x)) for x in (.1,.5,.9)))
    print('Rebuilt the two-readout comparison and uniform-chain tables.')
