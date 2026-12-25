"""Figure: partial sums of the divergent expansion of the density of a sum of two lognormal variables."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from expansion import partial, density
plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm", "font.size": 10, "pdf.fonttype": 42})
MU, C, W = [0, 0], [[1, .3], [.3, .5]], [1, 1]
fig, ax = plt.subplots(figsize=(5.8, 3.4))
for K, mk, ls, col in ((20, "o", "-", "black"), (100, "s", "--", "#0F4F9E"), (1000, "^", ":", "#C8590B")):
    t = mp.log(K); d = density(t, MU, C, W)
    e = [abs(float(partial(N, t, MU, C, W) / d - 1)) for N in range(19)]
    ax.semilogy(range(19), e, mk, ls=ls, color=col, ms=5, mfc="white", lw=1.4, label=f"$K={K}$")
    i = int(np.argmin(e)); ax.plot(i, e[i], mk, color=col, ms=6); print(K, i, ["%.1e" % x for x in e])
ax.set_xlabel("Order $N$ of the partial sum"); ax.set_ylabel("Relative error"); ax.set_ylim(1e-12, 1e10)
ax.set_xticks(range(0, 19, 3)); ax.grid(True, which="major", color="0.9", lw=.6); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(frameon=False, loc="upper left")
fig.tight_layout(); fig.savefig(sys.argv[1] + ".pdf"); fig.savefig(sys.argv[1] + ".png", dpi=170)
