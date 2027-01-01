# No Closed-Form Formula for Black–Scholes Spread and Basket Options

**Adrien Portier** · Master's student in Actuarial Science, UCLouvain, Belgium

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/spread-basket-options-nonexistence.pdf)
[![Hexagon](https://img.shields.io/badge/Hexagon-2612.08918v1-0d7a72.svg)](https://hexagonmath.org/2612.08918v1)
[![Zenodo](https://img.shields.io/badge/Zenodo-25869852-1682d4.svg)](https://zenodo.org/records/25869852)
[![alphaXiv](https://img.shields.io/badge/alphaXiv-10.83249%2F859j--2v69-9a2036.svg)](https://www.alphaxiv.org/abs/2612.lognormal-mixtures-spread-basket-options)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0008--5975--0419-A6CE39.svg)](https://orcid.org/0009-0008-5975-0419)
[![Code license: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-blue.svg)](LICENSE)
[![Paper license: CC BY 4.0](https://img.shields.io/badge/Paper_license-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

In the Black–Scholes model, an exchange option ($K=0$) is priced in closed form by Margrabe's formula, whereas no closed-form expression is known for a spread option with nonzero strike or for a basket option. The [manuscript](paper/spread-basket-options-nonexistence.pdf) proves a general differential-transcendence theorem for lognormal scale mixtures $e^{-U}Z$, and a second one for sums of any number of correlated lognormal variables. It deduces that nondegenerate Black–Scholes spread, basket, and discretely monitored arithmetic Asian option prices satisfy no algebraic differential equation on any open interval. This rules out finite expressions built from elementary functions, multivariate normal distribution functions $\Phi_d$ of any fixed dimension, classical special functions, compositions, antiderivatives, and local inverses. This repository contains the [LaTeX source](paper/spread-basket-options-nonexistence.tex) and the figures.

## Results

Let $(Z_1,Z_2)$ be a standard Gaussian pair with correlation $\rho$, and let $F_1,F_2\gt 0$ be the forward prices and $v_1,v_2\ge0$ the total volatilities of the two assets. The price of a spread option with strike $K$ is

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-spread-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-spread-light.svg">
    <img alt="Price of a spread option in the Black-Scholes model" src="assets/eq-spread-light.svg">
  </picture>
</p>

For $K=0$ it is given by Margrabe's formula.

**What a lognormal scale mixture is.** Take a real random variable $Z$ and an independent normal variable $U$ with mean $\mu_U$ and variance $\sigma_U^2\gt 0$. The variable $L=e^{-U}Z$ is $Z$ multiplied by an independent random scale $e^{-U}$, which has a lognormal distribution. Given $U=u$, the variable $L$ is $Z$ rescaled by $e^{-u}$, so its density is the average of the rescaled densities of $Z$:

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-mixture-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-mixture-light.svg">
    <img alt="Definition and density of a lognormal scale mixture" src="assets/eq-mixture-light.svg">
  </picture>
</p>

Two examples show why such mixtures are common.

- *Random volatility.* If $Z$ is standard normal, $L$ is a centered normal variable whose standard deviation $e^{-U}$ is itself random, as in a model with stochastic volatility. Its density is the integral above, and no closed form is known for it.
- *Spread options.* Write $Y_i=\log S_i(T)$ and $W=Y_1-Y_2$. The pair $(Y_1,Y_2)$ is Gaussian, so the regression of $Y_2$ on $W$ gives $Y_2=\alpha W-U$, with a constant $\alpha$ and a Gaussian $U$ independent of $W$. Then

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-spread-mixture-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-spread-mixture-light.svg">
    <img alt="The difference of two lognormal prices as a lognormal scale mixture" src="assets/eq-spread-mixture-light.svg">
  </picture>
</p>

The difference of the two prices is therefore a lognormal scale mixture, with $Z=e^{\alpha W}(e^W-1)$, and the spread price $V=\mathrm{E}[\max(L-K,0)]$ is the call price of this mixture at the strike $K$. For $K=0$ the exercise event $\\{W\gt 0\\}$ does not involve $U$, and a change of numéraire gives Margrabe's formula. For $K\ne0$ the strike enters the mixture, and the general theorem below shows that no closed form exists.

![A lognormal scale mixture, and the spread as one of them](assets/lognormal-mixture.png)

> Made for this page, by numerical integration. (a) Density of a standard normal variable $Z$ and of the mixtures $e^{-U}Z$ for $U$ normal with standard deviation $0.5$ and $1$, on a logarithmic scale: the random scale makes the peak sharper and the tails heavier. (b) Density of $S_1(T)-S_2(T)$ for $F_1=F_2=100$, total volatilities $v_1=0.30$ and $v_2=0.25$, and correlation $0.6$. The spread price with strike $K=5$ integrates $x-K$ against this density over the shaded region.

The general theorem needs a condition on the density $f_Z$ of $Z$ near $0$: either (A) its Taylor series at $0$ has a finite radius of convergence, or (B) it extends to a bounded, integrable, analytic function on a half-line. Condition (B) holds, for instance, for Gaussian, Cauchy, Student, and logistic densities. The table lists the results for $K\ne0$, for basket options, and for the general lognormal scale mixtures behind them.

| Problem | Nondegenerate case | Degenerate / explicit cases | Reference |
| :--- | :--- | :--- | :--- |
| Lognormal scale mixture e<sup>−<i>U</i></sup><i>Z</i> (density, CDF, quantile, call price) | Differentially transcendental on every open interval under condition (A) or (B) on <i>f</i><sub><i>Z</i></sub> at 0 | Shifted beta on ]<i>a</i>, <i>b</i>[ ∋ 0 with integer shapes <i>r</i>, <i>s</i> ∈ {1, 2, …}: explicit in elementary functions and Φ on each half-axis | Theorem&nbsp;1.2, Corollaries&nbsp;1.3–1.4 |
| Independent lognormal perturbation & (<i>m</i> + 1)-asset options | <i>F</i> ↦ E[max(<i>X</i><sub>0</sub> − <i>ε</i> <i>F</i> e<sup><i>U</i></sup> − <i>K</i>, 0)] differentially transcendental on every open interval of ]0, ∞[ | — | Theorem&nbsp;1.5 |
| Correlated two-asset spread option <i>K</i> ↦ <i>V</i>(<i>F</i><sub>1</sub>, <i>F</i><sub>2</sub>, <i>K</i>) | Differentially transcendental on every open interval of ℝ when <i>v</i><sub>1</sub>, <i>v</i><sub>2</sub> > 0 and &#124;<i>ρ</i>&#124; < 1 | Piecewise differentially algebraic when <i>v</i><sub>1</sub> = 0, <i>v</i><sub>2</sub> = 0, or &#124;<i>ρ</i>&#124; = 1 (and Margrabe point value at <i>K</i> = 0) | Theorem&nbsp;1.6 |
| Correlated two-asset spread & basket options vs. forward <i>F</i><sub>1</sub> or <i>F</i><sub>2</sub> | Differentially transcendental on every open interval of ]0, ∞[ for <i>v</i><sub>1</sub>, <i>v</i><sub>2</sub> > 0 and &#124;<i>ρ</i>&#124; < 1, when <i>K</i> > 0 (spread in <i>F</i><sub>2</sub>, basket in <i>F</i><sub>1</sub> or <i>F</i><sub>2</sub>) or <i>K</i> < 0 (spread in <i>F</i><sub>1</sub>) | Piecewise differentially algebraic when <i>v</i><sub>1</sub> = 0, <i>v</i><sub>2</sub> = 0, or &#124;<i>ρ</i>&#124; = 1 | Theorem&nbsp;1.7 |
| Correlated multi-asset spread (Cov(<i>Y</i><sub><i>j</i></sub>, <i>Y</i><sub><i>n</i></sub>) = Var(<i>Y</i><sub><i>n</i></sub>)) | Call price, density, CDF, and quantile differentially transcendental in the strike | — | Theorem&nbsp;1.8 |
| Sum <i>w</i><sub>1</sub>e<sup><i>Y</i><sub>1</sub></sup> + … + <i>w</i><sub><i>n</i></sub>e<sup><i>Y</i><sub><i>n</i></sub></sup> of any number <i>n</i> ≥ 2 of correlated lognormal variables, with a positive definite covariance matrix | Call price, density, CDF, and quantile differentially transcendental on ]0, ∞[ (quantile above P(<i>X</i> ≤ 0)): for all positive weights, and for weights of both signs under condition (1.9) of the manuscript | — | Theorem&nbsp;1.9, Corollary&nbsp;1.10(i) |
| Arithmetic Asian option, <i>n</i> ≥ 2 monitoring dates | Price differentially transcendental in the strike and in the initial price | — | Corollary&nbsp;1.10(ii) |
| Basket or spread of <i>n</i> assets vs. one forward price <i>F</i><sub><i>i</i></sub> | For <i>K</i> > 0 and <i>w</i><sub><i>i</i></sub> > 0, differentially transcendental if all the other weights are negative, or if they are all positive and Cov(<i>Y</i><sub><i>i</i></sub>, <i>Y</i><sub><i>l</i></sub>) > 0 for every <i>l</i> ≠ <i>i</i> | — | Theorem&nbsp;1.11 |

**Classes of functions.** The diagram compares these results with what was known.

![Classes of functions: known functions on the left, results of this paper on the right](assets/function-classes.png)

> Made for this page. Classes of functions, from the largest to the smallest. Left: known functions and results. Right (blue): results of the manuscript. Each function is placed in the smallest of these classes in which it is known to lie. The volatilities are positive, and the sums of lognormal variables have positive weights and a positive definite covariance matrix.

The proof shows that mixing by a nondegenerate lognormal factor multiplies the Taylor coefficients at $0^+$ by lognormal moments $\exp((m+q)\mu_U+\tfrac12(m+q)^2\sigma_U^2)$. Under condition (A) or (B), this super-Gevrey growth violates Maillet's theorem for formal solutions of algebraic differential equations.

For sums of $n$ variables, the density has no simple expansion near $0$ when $n\ge3$. The proof uses the other end of the half-line: at a large value $K$, the density divided by the density of its largest term is a series of terms $`K^{-\lambda}P_\lambda(\log K)`$ with polynomials $P_\lambda$, and the coefficients grow like the exponential of a square. An algebraic differential equation allows only a growth like a power of factorials.

![Structure of the proofs (Figure 2 of the manuscript)](assets/proof-structure.png)

## Illustration

![Exercise boundary and parameter classification for two-asset spread options](assets/spread-classification.png)

> Figure 1 of the manuscript. Left: in logarithmic coordinates $(y_2,y_1)=(\log S_2(T),\log S_1(T))$, the exercise region $\\{S_1(T)-S_2(T)\gt K\\}$ is a half-plane at $K=0$ (Margrabe's formula) and curved for $K\gt 0$. Right: classification in $(\rho,K)$ for $v_1,v_2\gt 0$, showing the differentially transcendental interior (Theorem 1.6(i)) and the piecewise differentially algebraic boundaries $\rho=\pm1$ (Theorem 1.6(ii)).

![Relative error of the partial sums of the expansion at infinity](assets/divergent-expansion.png)

> Figure 3 of the manuscript. Relative error of the partial sums of the expansion at infinity for the density of $`e^{Y_1}+e^{Y_2}`$ at three values of $K$, with the variances $1$ and $0.5$ and the covariance $0.3$. The reference density is computed by quadrature. The filled marker is the smallest error on each curve. The series is accurate for large $K$ but diverges for every $K$, and this divergence is what excludes an algebraic differential equation.

The proofs do not depend on any numerical computation.

## Reproduce the results

| Script | What it does |
| :--- | :--- |
| [`concept_figure.py`](figures/concept_figure.py) | Draws the figure of the lognormal mixture on this page. |
| [`function_classes.py`](figures/function_classes.py) | Draws the diagram of the classes of functions on this page. It needs LaTeX. |
| [`expansion.py`](figures/expansion.py) | Compares the partial sums of the expansion at infinity with quadrature, for two and three variables. |
| [`make_figure.py`](figures/make_figure.py) | Draws Figure 3. |

```sh
cd figures
python -m pip install numpy scipy mpmath matplotlib
python concept_figure.py
python function_classes.py
python expansion.py
python make_figure.py divergent-expansion
```

## Build the paper

```sh
cd paper
latexmk -pdf spread-basket-options-nonexistence.tex
```

## Use of AI

This paper was written with extensive help from AI tools: Claude Opus (Anthropic) and ChatGPT (OpenAI). They assisted with the proofs, the programs and the text. The author directed the work and is responsible for its content. The author has checked and understood all parts of the paper. The paper has not been peer reviewed, and corrections are welcome as issues in this repository.

## Citation

```bibtex
@misc{portier2026spreadbasket,
  title  = {No Closed-Form Formula for {B}lack--{S}choles Spread and Basket Options},
  author = {Portier, Adrien},
  year   = {2026},
  note   = {Preprint, Hexagon 2612.08918v1},
  doi    = {10.83249/859j-2v69},
  url    = {https://hexagonmath.org/2612.08918v1}
}
```

## License

The paper is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code under the [Apache License 2.0](LICENSE).
