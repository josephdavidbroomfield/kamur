import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch
import os
for f in fm.findSystemFonts():
    if 'inter' in f.lower(): fm.fontManager.addfont(f)
plt.rcParams['font.family']='Inter'
GREEN='#19312B'; GREY='#B9C0BD'; TEXT='#051B16'; SUB='#5B6663'; GRID='#E6E9E7'
OUT=os.path.dirname(__file__)

def hbar(ax, labels, values, colors, fmt, xmax):
    y=range(len(labels))[::-1]
    for yi,v,c in zip(y,values,colors):
        h=0.5
        # rounded data end: draw bar then round via FancyBboxPatch
        p=FancyBboxPatch((0,yi-h/2), v, h, boxstyle="round,pad=0,rounding_size=0.08", mutation_aspect=1/ (xmax/len(labels))*0+1, linewidth=0, facecolor=c)
        ax.barh(yi, v, height=h, color=c, linewidth=0)
        ax.text(v+xmax*0.015, yi, fmt(v), va='center', ha='left', fontsize=21, color=TEXT, fontweight='semibold')
    ax.set_yticks(list(y)); ax.set_yticklabels(labels, fontsize=20, color=TEXT)
    ax.set_xlim(0,xmax); ax.tick_params(axis='y', length=0, pad=12)
    ax.tick_params(axis='x', labelsize=16, colors=SUB, length=0)
    for s in ['top','right','left']: ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_color(GRID)
    ax.xaxis.grid(True, color=GRID, linewidth=1); ax.set_axisbelow(True)

def frame(title, sub, src):
    fig=plt.figure(figsize=(10.8,10.8), dpi=200, facecolor='white')
    fig.text(0.06,0.95,title,fontsize=34,fontweight='bold',color=TEXT,va='top')
    fig.text(0.06,0.80,sub,fontsize=19,color=SUB,va='top',linespacing=1.4)
    fig.text(0.06,0.035,src,fontsize=14,color=SUB,va='bottom')
    return fig

# 1. Keyword volume
kw=[("joint supplement for dogs",23866,GREEN),("glucosamine for dogs",21860,GREEN),("dog joint supplement",21811,GREEN),
    ("dog hip and joint supplement",9252,GREEN),("glucosamine chondroitin for dogs",5175,GREEN),("hip and joint chews for dogs",3908,GREEN),
    ("cosequin for dogs",69685,GREY),("dasuquin for large dogs",28758,GREY),("wuffes joint chews",22056,GREY)]
fig=frame("~22k searches a month\non each top term","Green: general searches\nGrey: searches for a competitor's brand","Monthly US searches. Source: Helium 10, 14 Dec 2026.")
ax=fig.add_axes([0.44,0.11,0.46,0.58])
hbar(ax,[k[0] for k in kw],[k[1] for k in kw],[k[2] for k in kw],lambda v:f"{v/1000:.1f}k",80000)
ax.set_xticks([0,20000,40000,60000,80000]); ax.set_xticklabels(['0','20k','40k','60k','80k'])
ax.axhline(2.5,color=GRID,linewidth=1)
fig.savefig(f"{OUT}/kamur-keyword-volume.png",facecolor='white'); plt.close(fig)

# 2. Price per chew (project brief, 14 Dec)
pc=[("Wuffes  ·  60 for $38.95",0.65,GREY),("Dasuquin  ·  84 for $49.99",0.60,GREY),("Kamur  ·  60 for $24.99",0.42,GREEN),
    ("Cosequin  ·  120 for $39.99",0.33,GREY),("YUMA'S  ·  240 for $23.99",0.10,GREY),("Petsology  ·  250 for $21.59",0.09,GREY),
    ("Vet Promise  ·  250 for $22.99",0.09,GREY)]
fig=frame("Same tub price as budget\nbrands, a quarter of the chews","Price per chew. Budget tubs cost about the same\nas Kamur but hold 240–250 chews, not 60.","Amazon prices and counts as of 14 Dec 2026 (Helium 10 and listings).")
ax=fig.add_axes([0.44,0.11,0.46,0.58])
hbar(ax,[p[0] for p in pc],[p[1] for p in pc],[p[2] for p in pc],lambda v:f"${v:.2f}",0.8)
ax.set_xticks([0,0.2,0.4,0.6,0.8]); ax.set_xticklabels(['$0','$0.20','$0.40','$0.60','$0.80'])
for t in ax.get_yticklabels():
    if t.get_text().startswith('Kamur'): t.set_fontweight('bold')
fig.savefig(f"{OUT}/kamur-price-per-chew.png",facecolor='white'); plt.close(fig)

# 3. PPC audit
fig=frame("Your ads have barely\nbeen seen in search","3 campaigns, 18 Oct–17 Dec: $14.20 spent,\n11 clicks, 0 sales","Source: Amazon Ads reports, pulled 18 Dec 2026. No data before 18 Oct.")
# table
rows=[("Campaign","Bids","Spend","Clicks","Sales"),
      ("Auto (Aug)","$0.50–1.50","$3.00","2","0"),
      ("Exact, 5 keywords (Oct)","$1.75–2.10","$6.30","3","0"),
      ("Video ad, 16 keywords (Aug)","$1.26–1.50","$4.90","6","0")]
xs=[0.06,0.50,0.68,0.80,0.90]; y0=0.68
for i,r in enumerate(rows):
    y=y0-i*0.052
    for j,(x,c) in enumerate(zip(xs,r)):
        fig.text(x,y,c,fontsize=18 if i else 15,color=TEXT if i else SUB,fontweight='semibold' if (i==0) else 'normal',va='center',ha='left')
    if i==0: fig.add_artist(plt.Line2D([0.06,0.95],[y-0.025,y-0.025],color=GRID,lw=1.5))
fig.text(0.06,0.455,"Where your Sponsored Products ads showed",fontsize=21,fontweight='semibold',color=TEXT)
fig.text(0.06,0.42,"Amazon's suggested bids on these terms: $5.50–6.43",fontsize=17,color=SUB)
pl=[("Other products' pages",4541,GREEN),("Rest of search results",189,GREEN),("Top of search",4,GREEN),("Off Amazon",5,GREEN)]
ax=fig.add_axes([0.38,0.11,0.50,0.25])
hbar(ax,[p[0] for p in pl],[p[1] for p in pl],[p[2] for p in pl],lambda v:f"{v:,}",5500)
ax.set_xticks([0,2000,4000]); ax.set_xticklabels(['0','2,000','4,000'])
fig.text(0.38,0.37,"Impressions",fontsize=15,color=SUB)
fig.savefig(f"{OUT}/kamur-ppc-audit.png",facecolor='white'); plt.close(fig)
print("ok")
