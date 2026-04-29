import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

SEED=1791
OUT=os.path.join(os.path.dirname(__file__),"chart_p2.png")
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"

rng=np.random.default_rng(SEED)
# Re-generates chart_p2.png using the same seed and parameters as the portfolio build.
# Run this script to reproduce or inspect the chart locally.
print(f"Chart script SEED={SEED}, OUT={OUT}")

bcr=3.5; y1=np.array([3.62,3.42,3.18,3.38]); y2=np.array([3.38,3.15,2.98,3.22])
q1=(y1+rng.normal(0,0.08,4)).clip(0.3); q2=(y2+rng.normal(0,0.08,4)).clip(0.3)
quarters=["Q1","Q2","Q3","Q4"]; x=np.arange(4); bw=0.32
fig,ax=plt.subplots(figsize=(11.5,4),dpi=150)
fig.patch.set_facecolor(LGREY); ax.set_facecolor(LGREY)
ax.bar(x-bw/2,q1,bw,label="Year 1",color=TEAL,edgecolor=NAVY,linewidth=0.6)
ax.bar(x+bw/2,q2,bw,label="Year 2",color=AMBER,edgecolor=NAVY,linewidth=0.6)
ax.axhline(bcr,color=RED,linestyle="--",linewidth=1.4,label=f"Base Claims Rate {bcr}%")
ax.set_xticks(x); ax.set_xticklabels(quarters)
ax.set_title("Ruff Transport -- Cargo Insurance & Claims Rate",color=NAVY,fontweight="bold",fontsize=11)
ax.set_ylabel("Claims Rate (%)",color=SLATE); ax.legend(fontsize=9)
for i,(a,b) in enumerate(zip(q1,q2)):
    ax.text(i-bw/2,a+bcr*0.015,f"{a:.2f}%",ha="center",fontsize=7.5,color=NAVY)
    ax.text(i+bw/2,b+bcr*0.015,f"{b:.2f}%",ha="center",fontsize=7.5,color=NAVY)
plt.tight_layout(); plt.savefig(OUT,dpi=150,bbox_inches="tight"); plt.close(); print("Saved:",OUT)
