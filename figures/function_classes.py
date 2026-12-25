"""Draws assets/function-classes.png: the classes of functions and the results of the paper.

Usage: python function_classes.py
Needs matplotlib and LaTeX.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams.update({"text.usetex": True, "font.family": "serif", "font.size": 10,
                     "text.latex.preamble": r"\usepackage{amsmath}"})
BLUE = "#1f4e8c"
WIDTH, STEP, LINE, GAP, PAD = 7.95, 0.17, 0.18, 0.08, 0.14
GREYS = ["1.0", "0.96", "0.91", "0.85"]

# Each class: title, short description, known functions, results of the paper.
# An item is a list of lines. The classes are listed from the largest one.
CLASSES = [
    ("All analytic functions", "listed here: no algebraic differential equation",
     [[r"$\Gamma(x)$: H\"older (1886)"],
      [r"Asian options, and sums of lognormal variables", r"with a unique largest variance, in the strike:",
       r"Sadchikov (2026), independent work"]],
     [[r"\textbf{spread price for} $\boldsymbol{|\rho|<1}$\textbf{:} in the strike (Theorem 1.6),",
       r"in a forward price if $K\neq0$ (Theorems 1.7, 1.11)"],
      [r"\textbf{basket price for} $\boldsymbol{|\rho|<1}$\textbf{:} in the strike $K>0$", r"(Theorem 1.9), in a forward price (Theorem 1.7)"],
      [r"sums of $n$ correlated lognormal variables: density,", r"stop-loss premium, quantile; Asian options, in the", r"strike or in the initial price (Corollary 1.10)"]]),
    ("Differentially algebraic functions", "Definition 1.1: algebraic differential equation of any order",
     [[r"Bessel, Airy, and elliptic functions"]],
     [[r"spread price for $\rho=\pm1$ and $v_1/v_2$ irrational,", r"piecewise in the strike (Theorem 1.6)"]]),
    (r"Formulas with $\boldsymbol{\Phi_d}$", "multivariate normal distribution functions",
     [[r"option on the maximum or the minimum", r"of two assets: Stulz (1982)"]],
     [[r"formulas with $\Phi_d$ are differentially algebraic", r"for every $d\geq1$ (Proposition 2.3)"]]),
    (r"Formulas with $\boldsymbol{\Phi}$", r"with algebraic functions, $\exp$, and $\log$",
     [[r"one asset: Black and Scholes (1973)"],
      [r"spread with $K=0$: Margrabe (1978)"]],
     [[r"spread price for $\rho=\pm1$ and $v_1/v_2$ rational,", r"piecewise in the strike (Theorem 1.6)"]]),
]


def column_height(items):
    return sum(LINE * len(lines) + GAP for lines in items)


def draw_items(ax, x, y, items, new):
    colour = BLUE if new else "black"
    for lines in items:
        ax.plot(x, y - LINE / 2, "s" if new else "o", ms=4.6, mew=0.9, mec=colour,
                mfc=BLUE if new else "white")
        for i, line in enumerate(lines):
            ax.text(x + 0.12, y - LINE * (i + 0.5), line, va="center_baseline", color=colour)
        y -= LINE * len(lines) + GAP


def draw(classes, name):
    heights = [0.34 + max(column_height(c[2]), column_height(c[3])) + 0.04 for c in classes]
    n = len(classes)
    bottom = 0.12
    height = bottom + PAD * (n - 1) + sum(heights) + 0.42
    fig = plt.figure(figsize=(WIDTH, height))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, WIDTH)
    ax.set_ylim(0, height)
    ax.axis("off")
    middle = 3.86
    top = height - 0.42
    ax.text(0.2, height - 0.21, r"\textbf{Known functions and results}", va="center")
    ax.text(middle + 0.12, height - 0.21, r"\textbf{Results of this paper}", va="center", color=BLUE)
    for k, (title, text, known, new) in enumerate(classes):
        x = 0.06 + STEP * k
        y0 = bottom + PAD * k
        ax.add_patch(Rectangle((x, y0), WIDTH - 2 * x, top - y0, fc=GREYS[k], ec="black", lw=0.9, zorder=k - 10))
        label = r"\textbf{%s}" % title + (r"\quad{\small(%s)}" % text if text else "")
        ax.text(x + 0.12, top - 0.17, label, va="center")
        y = top - 0.34
        draw_items(ax, x + 0.2, y, known, False)
        draw_items(ax, middle + 0.2, y, new, True)
        ax.plot([middle, middle], [top - heights[k] + 0.08, y - 0.01], color="0.45", lw=0.8, ls=(0, (4, 3)))
        top -= heights[k]
    here = os.path.dirname(os.path.abspath(__file__))
    fig.savefig(os.path.join(here, "..", "assets", name), dpi=220)


if __name__ == "__main__":
    draw(CLASSES, "function-classes.png")
