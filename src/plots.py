"""Black-and-white explanatory panels, from the published tables."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.ticker import NullLocator
root=Path(__file__).resolve().parents[1]

def read(name):return np.genfromtxt(root/'data'/(name+'.csv'),delimiter=',',names=True)

plt.rcParams.update({'font.size':10.2,'font.family':'DejaVu Sans','axes.spines.right':False,
 'axes.spines.top':False,'pdf.fonttype':42,'axes.labelsize':11,'axes.titlesize':11.3,'legend.fontsize':9.6})

def export(fig,key):
    for ext in ('pdf','png'):
        meta={'CreationDate':None,'ModDate':None} if ext=='pdf' else {}
        fig.savefig(root/'figures'/(key+'.'+ext),dpi=176,metadata=meta,bbox_inches='tight',pad_inches=.08)

a=read('reports'); b=read('radii'); v=read('speeds')['v_uniform_XX'][1]
fig,(x,y)=plt.subplots(1,2,figsize=(9.45,3.83)); fig.subplots_adjust(left=.08,right=.975,bottom=.17,top=.88,wspace=.34)
x.loglog(a['B'],a['G_axial_witness'],'k-',lw=2,label='Axial: symmetric encoding')
x.loglog(a['B'],a['G_transverse_opt'],'k--',lw=1.8,label='Transverse: optimum')
x.set(title='(a) Feedback gain at fixed channel',ylabel='Feedback gain  (gap units)',xlabel='Information budget  $B$  (nat)',xlim=(7e-8,1.4e-2),ylim=(6e-8,5e-2))
x.set_xticks(10.**np.arange(-7,-1));x.set_yticks(10.**np.arange(-7,-1));x.xaxis.set_minor_locator(NullLocator());x.yaxis.set_minor_locator(NullLocator())
i=24; high=a['G_axial_witness'][i]; low=a['G_transverse_opt'][i]
x.annotate('',xy=(1e-6,high),xytext=(1e-6,low),arrowprops=dict(arrowstyle='<->',lw=1.1,shrinkA=0,shrinkB=0))
x.text(1.3e-6,1.8e-5,'210.6×',fontsize=10.5,va='center')
x.legend(loc='lower right',frameon=False,borderaxespad=.08)
for w,ls,label in [('w8',':','8 sites'),('w16','--','16 sites'),('w32','-','32 sites')]:
    y.plot(b['t'],b[w],ls=ls,lw=1.9,color='k',label=label)
y.set(title='(b) Local ergotropy at fixed occupations',xlim=(0,26),ylim=(-.035,1.04),xlabel='Storage time  $t$  (inverse hopping)',ylabel=r'Accessible fraction  $\mathcal{W}_m/\mathcal{W}_*$')
y.legend(loc='center right',frameon=False,borderaxespad=.14,handlelength=2.)
for ax in (x,y):ax.tick_params(direction='out',width=.8,length=3)
export(fig,'evidence')
fig,ax=plt.subplots(figsize=(6.95,3.48)); fig.subplots_adjust(left=.11,right=.97,bottom=.17,top=.93)
ax.plot(b['t'],b['R50'],color='k',lw=1.3,drawstyle='steps-post',label='Minimum prefix $R_{1/2}$')
ax.plot(b['t'],b['t']*v,ls='--',color='.48',lw=1.6,label=r'Asymptotic slope $1.96764\ldots$')
ax.set(xlim=(0,80),ylim=(0,168),xlabel='Storage time  $t$',ylabel='Controlled sites');ax.legend(loc='upper left',frameon=False)
zoom=ax.inset_axes([.615,.15,.36,.325]); zoom.plot(b['t'],b['R50'],color='k',lw=1.3,drawstyle='steps-post');zoom.plot(b['t'],b['t']*v,ls='--',color='.48',lw=1.5)
zoom.set(xlim=(0,6),ylim=(0,13),xticks=[0,2,4,6],yticks=[0,6,12]);zoom.tick_params(labelsize=8)
export(fig,'radius')

# The feedback theorem: a kink in the optimal action and its information cost.
fig,(x,y)=plt.subplots(1,2,figsize=(8.4,3.48))
fig.subplots_adjust(left=.095,right=.975,bottom=.18,top=.87,wspace=.38)
p,m,u=10/17,.4,.2
high=p*u/2
x.plot([0,m,.8],[0,0,p*(.8-m)/2],color='k',lw=1.9)
x.plot([m-u,m+u],[0,high],'--',color='.26',lw=1.25)
x.plot([m-u,m+u],[0,high],'ko',ms=5,mfc='white',mew=1.4)
x.plot([m],[0],'ko',ms=5)
x.plot([m],[high/2],'ks',ms=5)
x.annotate('Mean ergotropy',xy=(m,high/2),xytext=(.045,.086),ha='left',fontsize=9.8,
           arrowprops=dict(arrowstyle='->',lw=.85,shrinkB=4))
x.text(.025,.011,'Identity',fontsize=9.6)
x.text(.71,.065,'Swap',fontsize=9.6,ha='center')
x.set(title='(a) Degenerate optimum at the mean state',xlabel='Axial polarization  $z$',ylabel='Work  (gap units)',
      xlim=(0,.82),ylim=(-.006,.125),xticks=[0,.2,.4,.6,.8],yticks=[0,.03,.06,.09,.12])
y.loglog(a['B'],a['G_axial_witness'],'k-',lw=1.85,label='Axial: symmetric encoding')
y.loglog(a['B'],a['G_transverse_opt'],'k--',lw=1.65,label='Transverse: optimum')
y.set(title='(b) Feedback under two readout bases',ylabel='Feedback gain  (gap units)',xlabel='Information budget  $B$  (nat)',xlim=(7e-8,1.4e-2),ylim=(6e-8,5e-2))
y.set_xticks(10.**np.arange(-7,-1));y.set_yticks(10.**np.arange(-7,-1));y.xaxis.set_minor_locator(NullLocator());y.yaxis.set_minor_locator(NullLocator())
i=np.argmin(abs(a['B']-1e-6))
y.annotate('',xy=(a['B'][i],a['G_axial_witness'][i]),xytext=(a['B'][i],a['G_transverse_opt'][i]),arrowprops=dict(arrowstyle='<->',lw=1.,shrinkA=0,shrinkB=0))
y.text(1.35e-6,1.85e-5,f"{a['ratio'][i]:.1f}×",fontsize=10,va='center')
y.legend(loc='lower right',frameon=False,borderaxespad=.08)
export(fig,'feedback')
