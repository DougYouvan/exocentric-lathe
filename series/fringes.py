"""Grayscale interference predictions of the hypothetical radial phase model."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def main():
    turns=np.linspace(0,1,600)
    fig, ax=plt.subplots(figsize=(7,3), constrained_layout=True)
    for m,style,tone in [(0,":",".48"),(1,"-",".1"),(2,"--",".35")]:
        ax.plot(turns,(1+np.cos(2*np.pi*m*turns))/2,ls=style,color=tone,lw=1.9,label=f"m = {m}")
    ax.set(xlabel="Depth separation in slip periods",ylabel="Equal-phase probability",ylim=(-.055,1.1),xlim=(0,1))
    ax.legend(frameon=False,ncol=3,loc="lower center",bbox_to_anchor=(.5,1))
    ax.spines[["top","right"]].set_visible(False)
    with plt.rc_context({"svg.hashsalt":"youvan-fringes"}):
        fig.savefig(Path(__file__).with_name("fringes.svg"),metadata={"Date":None})
    plt.close(fig)

if __name__=="__main__":
    main()
