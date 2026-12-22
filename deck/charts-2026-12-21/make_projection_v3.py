import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Rectangle
import os
for f in fm.findSystemFonts():
    if 'inter' in f.lower(): fm.fontManager.addfont(f)
plt.rcParams['font.family']='Inter'
GREEN='#19312B'; GREY='#B9C0BD'; TEXT='#051B16'; SUB='#5B6663'; GRID='#E6E9E7'; TINT='#E9F1EE'
OUT=os.path.dirname(os.path.abspath(__file__))

def frame(title, sub, src):
    fig=plt.figure(figsize=(10.8,10.8), dpi=200, facecolor='white')
    fig.text(0.06,0.95,title,fontsize=34,fontweight='bold',color=TEXT,va='top',linespacing=1.15)
    fig.text(0.06,0.80,sub,fontsize=19,color=SUB,va='top',linespacing=1.4)
    fig.text(0.06,0.035,src,fontsize=13,color=SUB,va='bottom',linespacing=1.4)
    return fig

# 2. Projection, months 1-3
base=[33,66,108]
fig=frame("~35 → ~65 → ~110 units\na month, months 1–3",
          "At $1,500 a month of ads. Built on Kamur's results\nand Amazon averages: a guide, not a guarantee.",
          "*Sales minus ads, per-sale Amazon fees and a ~$4 unit cost (to confirm), before our fee.\nOrganic sales add 10% → 40% on top as rank builds. Estimates, not guarantees.")
ax=fig.add_axes([0.10,0.37,0.84,0.29])
import numpy as np
x=np.arange(3); w=0.32
for xi,b in enumerate(base):
    ax.bar(xi,b,0.5,color=GREEN,linewidth=0)
    ax.text(xi,b+3,["~35","~65","~110"][xi],ha='center',va='bottom',fontsize=20,fontweight='bold',color=TEXT)
ax.set_xticks(x); ax.set_xticklabels(["Month 1","Month 2","Month 3"],fontsize=19,color=TEXT)
ax.set_ylim(0,130); ax.set_yticks([0,50,100]); ax.tick_params(axis='y',labelsize=15,colors=SUB,length=0); ax.tick_params(axis='x',length=0,pad=10)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color(GRID); ax.yaxis.grid(True,color=GRID,linewidth=1); ax.set_axisbelow(True)
# table
cols=[0.50,0.67,0.84]
trows=[("Projection","Month 1","Month 2","Month 3"),
       ("Average cost per click","$2.50","$2.00","$1.75"),
       ("Clicks ($1,500 of ads)","~600","~750","~860"),
       ("Clicks that buy","5%","7%","9%"),
       ("Units sold","~35","~65","~110"),
       ("Left after costs*","–$1,070","–$650","–$100")]
y0=0.29
for i,r in enumerate(trows):
    y=y0-i*0.036
    fig.text(0.06,y,r[0],fontsize=15 if i==0 else 17,color=SUB if i==0 else TEXT,va='center',fontweight='normal')
    for c,v in zip(cols,r[1:]):
        fig.text(c,y,v,fontsize=15 if i==0 else 17,color=SUB if i==0 else TEXT,va='center',ha='center',fontweight='semibold' if i in (4,) else 'normal')
    if i==0: fig.add_artist(plt.Line2D([0.06,0.95],[y-0.02,y-0.02],color=GRID,lw=1.5))
fig.savefig(f"{OUT}/kamur-projection-v3.png",facecolor='white'); plt.close(fig)
