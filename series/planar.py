"""Draw the planar cutter readout and the side elevation of a marked helix."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def main():
    t = np.linspace(0, 2*np.pi, 721)
    r = 1 + .4*np.cos(3*t)
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.9), constrained_layout=True)
    for ax in axes:
        ax.axhline(0, color=".77", lw=.7)
        ax.axvline(0, color=".77", lw=.7)
        ax.spines[["top","right"]].set_visible(False)
    axes[0].plot(r*np.cos(t), r*np.sin(t), color=".12", lw=1.8)
    axes[0].plot(0,0,"+",color="black")
    axes[0].set(aspect="equal", title="Radial cutter on a disk", xlabel="x", ylabel="y")
    axes[1].plot(t/(2*np.pi),np.cos(t),color=".12",lw=1.8)
    axes[1].set(title="Side view of one helical turn", xlabel="axial distance / pitch", ylabel="lateral displacement / offset")
    with plt.rc_context({"svg.hashsalt":"youvan-planar"}):
        fig.savefig(Path(__file__).with_name("planar.svg"),metadata={"Date":None})
    plt.close(fig)

if __name__ == "__main__":
    main()
