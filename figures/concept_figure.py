"""Figure of the README: what a lognormal scale mixture is, and why a spread option is the call price of one.

Usage: python concept_figure.py [output folder]   (default: ../assets). Numerical integration only, no simulation.
"""
import os, sys
import numpy as np
from scipy.integrate import quad
from scipy.stats import norm
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'font.family': 'serif', 'font.size': 13, 'text.usetex': True,
                     'text.latex.preamble': r'\usepackage[T1]{fontenc}\usepackage{lmodern,amsmath}'})
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
INK, GREY, BLUE = '#1f2328', '#6e7781', '#1f6feb'


def mixture_density(x, s):
    """Density of exp(-U) Z with Z standard normal and U normal(0, s^2): E[e^U phi(x e^U)]."""
    return quad(lambda u: np.exp(u) * norm.pdf(x * np.exp(u)) * norm.pdf(u, scale=s), -8 * s, 8 * s, limit=200)[0]


F1, F2, V1, V2, RHO, K = 100.0, 100.0, 0.30, 0.25, 0.6, 5.0
m1, m2 = np.log(F1) - V1 ** 2 / 2, np.log(F2) - V2 ** 2 / 2


def spread_density(d):
    """Density of S1 - S2 at d, with (log S1, log S2) Gaussian: integral over s = S2 of the joint lognormal density."""
    def joint(s1, s2):
        z1, z2 = (np.log(s1) - m1) / V1, (np.log(s2) - m2) / V2
        q = (z1 ** 2 - 2 * RHO * z1 * z2 + z2 ** 2) / (1 - RHO ** 2)
        return np.exp(-q / 2) / (2 * np.pi * V1 * V2 * np.sqrt(1 - RHO ** 2) * s1 * s2)
    lo = max(0.0, -d) + 1e-9
    return quad(lambda s: joint(d + s, s), lo, 2000, limit=400, points=[max(lo, 60), max(lo, 100), max(lo, 160)])[0]


fig, (ax, bx) = plt.subplots(2, 1, figsize=(10.6, 9.6))
x = np.linspace(-6, 6, 241)
ax.plot(x, norm.pdf(x), color=INK, lw=2.2, label=r'$Z$ standard normal (no mixing)')
for s, style in ((0.5, '--'), (1.0, (0, (1, 1.5)))):
    ax.plot(x, [mixture_density(t, s) for t in x], color=BLUE if s == 0.5 else GREY, lw=1.8, ls=style,
            label=r'$e^{-U}Z$ with $U\sim\mathcal N(0,%s^2)$' % ('0.5' if s == 0.5 else '1'))
ax.set_yscale('log'); ax.set_ylim(1e-5, 2); ax.set_xlim(-6, 6)
ax.set_xlabel(r'$x$'); ax.set_ylabel('density (logarithmic scale)')
ax.spines[['top', 'right']].set_visible(False)
ax.legend(loc='upper right', frameon=False, fontsize=12)
ax.set_title(r'(a) A random lognormal scale makes the tails heavier', loc='left', fontsize=14)

d = np.linspace(-45, 60, 211)
fd = np.array([spread_density(t) for t in d])
bx.plot(d, fd, color=INK, lw=2.0, label=r'density of $S_1(T)-S_2(T)$')
sel = d >= K
bx.fill_between(d[sel], 0, fd[sel], color=BLUE, alpha=0.18, hatch='///', edgecolor=BLUE, lw=0,
                label=r'exercise region $S_1(T)-S_2(T)>K$')
bx.axvline(K, color=BLUE, lw=1.2); bx.text(K + 1.5, fd.max() * 0.45, r'strike $K=%g$' % K, color=BLUE, fontsize=13)
bx.set_xlim(-45, 60); bx.set_ylim(0, fd.max() * 1.15)
bx.set_xlabel(r'$S_1(T)-S_2(T)$'); bx.set_ylabel('density')
bx.spines[['top', 'right']].set_visible(False)
bx.legend(loc='upper left', frameon=False, fontsize=12)
bx.set_title(r'(b) The spread is a lognormal scale mixture', loc='left', fontsize=14)
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'lognormal-mixture.png'), dpi=150, facecolor='white')
print('wrote', os.path.join(OUT, 'lognormal-mixture.png'), 'mass', np.trapz(fd, d))
