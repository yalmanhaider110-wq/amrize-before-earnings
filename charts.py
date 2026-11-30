"""Rebuild the two research figures. Requires matplotlib 3.10."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from model import ROOT, PARAMS, implied_margin, market_wacc, quarter, valuation, volume_signals

NAVY, GREEN, GOLD, GRAY = "#193b42","#087e71","#aa6235","#68797c"
plt.rcParams.update({"font.family":"DejaVu Sans","axes.spines.top":False,"axes.spines.right":False,
                     "axes.spines.left":False,"axes.spines.bottom":False,"axes.labelcolor":GRAY,
                     "xtick.color":GRAY,"ytick.color":GRAY,"font.size":10})


def volume_chart():
    series = volume_signals()
    fig, ax = plt.subplots(figsize=(9.2,4.1),layout="constrained")
    for col,label,color,offset in [("regional_yoy","Plant-district median",GOLD,-.16),
                                  ("national_yoy","USGS national",GRAY,0)]:
        ax.scatter([i+offset for i in range(3)],[s[col] for s in series],s=70,color=color,label=label)
    ax.scatter([.15,1.15],[s["actual"]/s["prior"]-1 for s in series[:2]],color=NAVY,s=100,label="Amrize reported",zorder=4)
    ax.scatter([2.15],[series[2]["forecast"]/series[2]["prior"]-1],s=110,facecolors="white",
               edgecolors=GREEN,linewidth=2.4,label="Amrize forecast",zorder=4)
    ax.annotate("+1.63%",(2.15,.0163),xytext=(9,-10),textcoords="offset points",color=GREEN,weight="bold")
    ax.set_xticks(range(3),["Q2 2026\nJanuary signal","Q3 2026\nMay signal","Q4 2026E\nAugust signal"])
    ax.set_xlim(-.45,2.55);ax.set_ylim(-.065,.135)
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0));ax.grid(axis="y",alpha=.17)
    ax.axhline(0,color=GRAY,lw=.8);ax.set_ylabel("Year-over-year change")
    ax.legend(loc="upper center",bbox_to_anchor=(.5,-.17),ncol=4,frameon=False,fontsize=8.5)
    ax.set_title("Regional shipments and the company’s quarterly volume",loc="left",fontsize=15,color=NAVY,weight="bold",pad=12)
    fig.savefig(ROOT/"research/volume.png",dpi=180);plt.close(fig)


def sensitivity_chart():
    q=quarter("base",volume_signals()[-1]["forecast"])
    rates=[.075,.08,.085,.09,.095];growth=[.015,.02,.025,.03,.035]
    grid=[[valuation(q,wacc=w,terminal_growth=g)["value"] for g in growth] for w in rates]
    fig,ax=plt.subplots(figsize=(7.5,3.65),layout="constrained")
    from matplotlib.colors import LinearSegmentedColormap
    cm=LinearSegmentedColormap.from_list("value",["#e9eeeb","#b7d4c7","#3c827a","#153d43"])
    ax.imshow(grid,cmap=cm,aspect="auto")
    for i,row in enumerate(grid):
        for j,val in enumerate(row):
            ax.text(j,i,f"${val:.2f}",ha="center",va="center",color="white" if val>40 else NAVY,weight="bold" if i==j==2 else "normal")
    from matplotlib.patches import Rectangle
    ax.add_patch(Rectangle((1.5,1.5),1,1,fill=False,color=GOLD,linewidth=2.7))
    ax.set_xticks(range(5),[f"{g:.1%}" for g in growth]);ax.set_yticks(range(5),[f"{w:.1%}" for w in rates])
    ax.set_xlabel("Perpetual growth");ax.set_ylabel("Discount rate")
    ax.set_title("Equity value per share",loc="left",color=NAVY,weight="bold",fontsize=14,pad=9)
    fig.savefig(ROOT/"research/sensitivity.png",dpi=180);plt.close(fig)


def expectations_chart():
    q = quarter("base", volume_signals()[-1]["forecast"])
    rates = [0.075 + i*0.00025 for i in range(81)]
    fig, ax = plt.subplots(figsize=(9.2,3.55),layout="constrained")
    ax.plot(rates,[implied_margin(q,wacc=w) for w in rates],color=GREEN,lw=3)
    assumed = PARAMS["dcf"]["materials_terminal_margin"]
    ax.axhline(assumed,color=GRAY,lw=1.2,ls="--")
    for x,y,desc,offset in [
        (market_wacc(q),assumed,"7.52% WACC at the base margin",(8,8)),
        (.085,implied_margin(q),"35.6% margin at 8.5% WACC",(8,-18))]:
        ax.scatter(x,y,s=52,color=NAVY,zorder=4)
        ax.annotate(desc,(x,y),xytext=offset,textcoords="offset points",color=NAVY,fontsize=9)
    ax.set_xticks([.075,.08,.085,.09,.095]);ax.xaxis.set_major_formatter(PercentFormatter(1,decimals=1))
    ax.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    ax.set_ylabel("Required FY31 Materials margin");ax.set_xlabel("Discount rate")
    ax.set_title("What margin would justify $44.25 per share?",loc="left",fontsize=15,weight="bold",color=NAVY)
    ax.grid(axis="y",alpha=.16);ax.set_ylim(.291,.425)
    fig.savefig(ROOT/"research/market-expectations.png",dpi=180);plt.close(fig)


if __name__=="__main__":
    expectations_chart()
    volume_chart()
    sensitivity_chart()
