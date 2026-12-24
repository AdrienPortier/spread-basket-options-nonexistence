# Nonexistence of Closed-Form Formulas for Lognormal Scale Mixtures: Applications to Black–Scholes Spread and Basket Options

**Adrien Portier**

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/spread-basket-options-nonexistence.pdf)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)

In the Black–Scholes model, an exchange option ($K=0$) is priced in closed form by Margrabe's formula, whereas no closed-form expression is known for a spread option with nonzero strike or for a basket option. The [manuscript](paper/spread-basket-options-nonexistence.pdf) proves a general differential-transcendence theorem for lognormal scale mixtures $e^{-U}Z$ and deduces that nondegenerate Black–Scholes spread and basket option prices satisfy no algebraic differential equation on any open interval. This rules out finite expressions built from elementary functions, multivariate normal distribution functions $\Phi_d$ of any fixed dimension, classical special functions, compositions, antiderivatives, and local inverses. This repository contains the [LaTeX source](paper/spread-basket-options-nonexistence.tex) and the figures.

## Results

Let $(Z_1,Z_2)$ be a standard Gaussian pair with correlation $\rho$, and let $F_1,F_2>0$ be the forward prices and $v_1,v_2\ge0$ the total volatilities of the two assets. The price of a spread option with strike $K$ is

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/eq-spread-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/eq-spread-light.svg">
    <img alt="Price of a spread option in the Black-Scholes model" src="assets/eq-spread-light.svg">
  </picture>
</p>

For $K=0$ it is given by Margrabe's formula. The table lists the results for $K\ne0$, for basket options, and for the general lognormal scale mixtures behind them.

| Problem | Nondegenerate case | Degenerate / explicit cases | Reference |
| :--- | :--- | :--- | :--- |
| Lognormal scale mixture $e^{-U}Z$ (density, CDF, quantile, call price) | Differentially transcendental on every open interval under condition (A) or (B) on $f_Z$ at $0$ | Shifted beta on $]a,b[\,\ni0$ with integer shapes $r,s\in\mathbb{Z}_{\ge1}$: explicit in elementary functions and $\Phi$ on each half-axis | Theorem 1.2, Corollaries 1.3–1.4 |
| Independent lognormal perturbation & $(m+1)$-asset options | $F\mapsto\mathrm{E}[\max(X_0-\varepsilon Fe^U-K,0)]$ differentially transcendental on every open interval of $]0,\infty[$ | — | Theorem 1.5 |
| Correlated two-asset spread option $K\mapsto V(F_1,F_2,K)$ | Differentially transcendental on every open interval of $\mathbb{R}$ when $v_1,v_2>0$ and $\lvert\rho\rvert<1$ | Piecewise differentially algebraic when $v_1=0$, $v_2=0$, or $\lvert\rho\rvert=1$ (and Margrabe point value at $K=0$) | Theorem 1.6 |
| Correlated two-asset spread & basket options vs. forward $F_1$ or $F_2$ | Differentially transcendental on every open interval of $]0,\infty[$ for $v_1,v_2>0$ and $\lvert\rho\rvert<1$, when $K>0$ (spread in $F_2$, basket in $F_1$ or $F_2$) or $K<0$ (spread in $F_1$) | Piecewise differentially algebraic when $v_1=0$, $v_2=0$, or $\lvert\rho\rvert=1$ | Theorem 1.7 |
| Correlated multi-asset spread ($\operatorname{Cov}(Y_j,Y_n)=\operatorname{Var}(Y_n)$) | Call price, density, CDF, and quantile differentially transcendental in the strike | — | Theorem 1.8 |

The proof shows that mixing by a nondegenerate lognormal factor multiplies the Taylor coefficients at $0^+$ by lognormal moments $\exp((m+q)\mu_U+\tfrac12(m+q)^2\sigma_U^2)$. Under condition (A) or (B), this super-Gevrey growth violates Maillet's theorem for formal solutions of algebraic differential equations.

![Structure of the proofs (Figure 2 of the manuscript)](assets/proof-structure.png)

## Illustration

![Exercise boundary and parameter classification for two-asset spread options](assets/spread-classification.png)

> Figure 1 of the manuscript. Left: in logarithmic coordinates $(y_2,y_1)=(\log S_2(T),\log S_1(T))$, the exercise region $\{S_1(T)-S_2(T)>K\}$ is a half-plane at $K=0$ (Margrabe's formula) and curved for $K>0$. Right: classification in $(\rho,K)$ for $v_1,v_2>0$, showing the differentially transcendental interior (Theorem 1.6(i)) and the piecewise differentially algebraic boundaries $\rho=\pm1$ (Theorem 1.6(ii)).

The proofs do not depend on any numerical computation.

## Build the manuscript

```sh
cd paper
latexmk -pdf spread-basket-options-nonexistence.tex
```

## Citation

```bibtex
@misc{portier2026spreadbasket,
  title  = {Nonexistence of Closed-Form Formulas for Lognormal Scale Mixtures: Applications to {B}lack--{S}choles Spread and Basket Options},
  author = {Portier, Adrien},
  year   = {2026},
  note   = {Preprint}
}
```
