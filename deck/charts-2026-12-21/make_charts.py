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

# 1. Positioning: price per chew and the reason to pay
fig=frame("Leaders give shoppers a reason\nto pay. Kamur's page needs one.",
          "Price per chew, and the main claim each page makes",
          "Amazon and brand pages, 18 Dec 2026; budget tubs 14 Dec. Wuffes 90%+ from its ad.\nClaims are the brands' own words, not checked by us.")
rows=[("Wuffes","60 for $38.95","$0.65","“Vet Recommended”; 90%+ of\nowners rate it for mobility",False),
      ("Dasuquin","84 for $49.99","$0.60","“#1 veterinarian recommended”;\n600 mg glucosamine; made in the US",False),
      ("Kamur","60 for $24.99","$0.42","Your reason goes here:\nwhat makes Kamur better?",True),
      ("Chew + Heal","60 for $24.99","$0.42","“Made in the USA”",False),
      ("Cosequin tablets","132 for $34.91","$0.26","“#1 vet recommended retail\njoint health supplement brand”",False),
      ("Budget tubs","240–250 for $22–24","$0.09–0.10","Price and count only",False)]
x1,x2,x3=0.06,0.42,0.58
ytop=0.70; rh=0.098
fig.text(x1,ytop+0.02,"Product",fontsize=15,color=SUB,va='bottom')
fig.text(x2,ytop+0.02,"Per chew",fontsize=15,color=SUB,va='bottom')
fig.text(x3,ytop+0.02,"Reason to pay on the page",fontsize=15,color=SUB,va='bottom')
fig.add_artist(plt.Line2D([0.06,0.95],[ytop+0.01,ytop+0.01],color=GRID,lw=1.5))
for i,(b,pack,pc,claim,me) in enumerate(rows):
    yc=ytop-rh*(i+0.5)
    if me:
        fig.add_artist(FancyBboxPatch((0.045,yc-rh/2+0.006),0.915,rh-0.012,boxstyle="round,pad=0,rounding_size=0.012",
                       transform=fig.transFigure,facecolor=TINT,edgecolor=GREEN,linewidth=2))
    w='bold' if me else 'semibold'
    fig.text(x1,yc+0.014,b,fontsize=21,fontweight=w,color=TEXT,va='center')
    fig.text(x1,yc-0.022,pack,fontsize=15,color=SUB,va='center')
    fig.text(x2,yc,pc,fontsize=24 if len(pc)<6 else 20,fontweight='bold' if me else 'semibold',color=GREEN if me else TEXT,va='center')
    fig.text(x3,yc,claim,fontsize=16.5,color=GREEN if me else TEXT,fontweight='bold' if me else 'normal',va='center',linespacing=1.3)
    if i<len(rows)-1 and not me and not rows[i+1][4]:
        fig.add_artist(plt.Line2D([0.06,0.95],[yc-rh/2,yc-rh/2],color=GRID,lw=1))
fig.savefig(f"{OUT}/kamur-positioning.png",facecolor='white'); plt.close(fig)

# 2. Projection, months 1-3
base=[33,66,108]; low=[16.5,25,35]
fig=frame("~35 → ~65 → ~110 units\na month, months 1–3",
          "Base case at $1,500 a month of ads. Low case: clicks\ncost more and fewer shoppers buy.",
          "*Sales minus ads, per-sale Amazon fees and a ~$4 unit cost (to confirm), before our fee.\nOrganic sales add 10% → 40% on top as rank builds. Estimates, not guarantees.")
ax=fig.add_axes([0.10,0.37,0.84,0.29])
import numpy as np
x=np.arange(3); w=0.32
for xi,(b,l) in enumerate(zip(base,low)):
    ax.bar(xi-w/2-0.01,b,w,color=GREEN,linewidth=0)
    ax.bar(xi+w/2+0.01,l,w,color=GREY,linewidth=0)
    ax.text(xi-w/2-0.01,b+3,["~35","~65","~110"][xi],ha='center',va='bottom',fontsize=20,fontweight='bold',color=TEXT)
    ax.text(xi+w/2+0.01,l+3,["~15","~25","~35"][xi],ha='center',va='bottom',fontsize=18,color=TEXT)
ax.set_xticks(x); ax.set_xticklabels(["Month 1","Month 2","Month 3"],fontsize=19,color=TEXT)
ax.set_ylim(0,130); ax.set_yticks([0,50,100]); ax.tick_params(axis='y',labelsize=15,colors=SUB,length=0); ax.tick_params(axis='x',length=0,pad=10)
for s in ['top','right','left']: ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color(GRID); ax.yaxis.grid(True,color=GRID,linewidth=1); ax.set_axisbelow(True)
fig.add_artist(Rectangle((0.06,0.685),0.022,0.022,transform=fig.transFigure,facecolor=GREEN))
fig.text(0.09,0.696,"Base",fontsize=16,color=TEXT,va='center')
fig.add_artist(Rectangle((0.20,0.685),0.022,0.022,transform=fig.transFigure,facecolor=GREY))
fig.text(0.23,0.696,"Low",fontsize=16,color=TEXT,va='center')
# table
cols=[0.50,0.67,0.84]
trows=[("Base case","Month 1","Month 2","Month 3"),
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
fig.savefig(f"{OUT}/kamur-projection.png",facecolor='white'); plt.close(fig)
print('ok')
