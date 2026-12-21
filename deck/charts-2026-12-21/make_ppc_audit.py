import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import os
for f in fm.findSystemFonts():
    if 'inter' in f.lower(): fm.fontManager.addfont(f)
plt.rcParams['font.family']='Inter'
GREEN='#19312B'; ORANGE='#C4501F'; TEXT='#051B16'; SUB='#5B6663'; GRID='#E6E9E7'
OUT=os.path.dirname(os.path.abspath(__file__))
fig=plt.figure(figsize=(10.8,10.8), dpi=200, facecolor='white')
fig.text(0.06,0.95,"Your ads have barely\nbeen seen in search",fontsize=34,fontweight='bold',color=TEXT,va='top')
fig.text(0.06,0.80,"3 campaigns since 18 Aug: $84.69, 71 clicks,\n$1.19 a click. 1 sale, from the video ad",fontsize=19,color=SUB,va='top',linespacing=1.4)
rows=[("Campaign","Your bids","Suggested","Spend","Clicks","Per click","Sales"),
      ("Auto (Aug)","$0.50–1.50","$0.92–2.50","$29.96","21","$1.43","0"),
      ("Exact (Oct)","$1.75–2.10","$7.95–11.62","$11.30","7","$1.61","0"),
      ("Video ad (Aug)","$1.26–1.50","$1.03","$43.43","43","$1.01","1")]
xs=[0.06,0.30,0.45,0.615,0.725,0.80,0.915]; y0=0.665
for i,r in enumerate(rows):
    y=y0-i*0.05
    for j,(x,c) in enumerate(zip(xs,r)):
        bold = (i==0) or (i==3 and j in (0,5,6))
        fig.text(x,y,c,fontsize=15 if i==0 else 16.5,color=SUB if i==0 else TEXT,fontweight='semibold' if bold else 'normal',va='center',ha='left')
    if i==0: fig.add_artist(plt.Line2D([0.06,0.97],[y-0.024,y-0.024],color=GRID,lw=1.5))
fig.text(0.06,0.455,"Where the $85 went: spend by target since August",fontsize=20,fontweight='semibold',color=TEXT)
fig.text(0.06,0.42,"Only one target made a sale",fontsize=16.5,color=SUB)
bars=[("Auto: close match",21.66,GREEN),("Video: glucosamine for dogs",9.05,GREEN),("Auto: loose match",8.30,GREEN),
      ("Exact: hip & joint supplement for dogs",7.53,GREEN),("Video: joint supplement for dogs",5.97,ORANGE),
      ("Video: hip & joint supplement for dogs",5.02,GREEN),("Video: hip & joint chews for dogs",3.94,GREEN),
      ("Exact: joint supplement for dogs",3.77,GREEN),("11 other video keywords",19.45,GREEN)]
ax=fig.add_axes([0.50,0.085,0.36,0.31])
y=list(range(len(bars)))[::-1]; xmax=26
for yi,(lab,v,c) in zip(y,bars):
    ax.barh(yi,v,height=0.58,color=c,linewidth=0)
    t=f"${v:.2f}"+("  · 1 sale" if c==ORANGE else "")
    ax.text(v+xmax*0.02,yi,t,va='center',ha='left',fontsize=15,color=TEXT,fontweight='semibold')
ax.set_yticks(y); ax.set_yticklabels([b[0] for b in bars],fontsize=14.5,color=TEXT)
ax.set_xlim(0,xmax); ax.set_xticks([]); ax.tick_params(axis='y',length=0,pad=10)
for s in ['top','right','bottom']: ax.spines[s].set_visible(False)
ax.spines['left'].set_color(GRID)
ax.axhline(0.5,color=GRID,lw=1)
fig.text(0.06,0.03,"Source: Amazon Ads console, lifetime to 21 Dec 2026. Auto and Exact = Sponsored Products.",fontsize=13,color=SUB,va='bottom')
fig.savefig(f"{OUT}/kamur-ppc-audit-cpc.png",facecolor='white'); plt.close(fig)
print("ok")
