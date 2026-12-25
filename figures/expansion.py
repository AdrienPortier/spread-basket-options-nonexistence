"""Check of the expansion at infinity of the density of w_1 e^{Y_1} + ... + w_n e^{Y_n} (n = 2 and 3).

Partial sums of order N are compared with the density computed by quadrature (mpmath, 40 digits)."""
import itertools, math, sys
import mpmath as mp
mp.mp.dps = 40

def data(a, mu, C, w):
    n = len(mu); L = [l for l in range(n) if l != a]; v2 = mp.mpf(C[a][a])
    be = {l: mp.mpf(C[a][l]) / v2 for l in L}; m = {l: mu[l] - be[l] * mu[a] for l in L}
    G = {(l, k): mp.mpf(C[l][k]) - mp.mpf(C[a][l]) * C[a][k] / v2 for l in L for k in L}
    return L, v2, be, m, G

def psi(a, t, mu, C, w):                                   # density of w_a e^{Y_a} at e^t
    v2 = mp.mpf(C[a][a]); b = mu[a] + mp.log(w[a])
    return mp.exp(-t - (t - b) ** 2 / (2 * v2)) / mp.sqrt(2 * mp.pi * v2)

def term(a, j, t, mu, C, w):                               # term of multi-index j
    L, v2, be, m, G = data(a, mu, C, w); k = sum(j); b = mu[a] + mp.log(w[a])
    jb = sum(x * be[l] for x, l in zip(j, L))
    c = mp.mpf(-1) ** k
    for x, l in zip(j, L): c *= (w[l] * mp.exp(m[l] - be[l] * mp.log(w[a]))) ** x / mp.factorial(x)
    c *= mp.exp(sum(x * y * G[l, q] for x, l in zip(j, L) for y, q in zip(j, L)) / 2)
    # (e^{-t} d/dt)^k exp(phi) / exp(phi), phi = -(t-b)^2/(2 v2) + (jb-1) t, as a polynomial in s = t - t0
    d1, d2 = -(t - b) / v2 + jb - 1, -1 / v2
    p = [mp.mpf(1)]
    for r in range(k):                                     # p -> p' + (phi' - r) p
        q = [mp.mpf(0)] * (len(p) + 1)
        for i, z in enumerate(p):
            if i: q[i - 1] += i * z
            q[i] += (d1 - r) * z; q[i + 1] += d2 * z
        p = q
    return c * psi(a, t, mu, C, w) * mp.exp((jb - k) * t) * p[0]

def partial(N, t, mu, C, w):
    n = len(mu); top = max(C[l][l] for l in range(n) if w[l] > 0); s = mp.mpf(0)
    for a in range(n):
        if w[a] > 0 and C[a][a] == top:
            for j in itertools.product(range(N + 1), repeat=n - 1):
                if sum(j) <= N: s += term(a, j, t, mu, C, w)
    return s

def density(t, mu, C, w):
    """n = 2: integral over (y_1,y_2) on the curve w_1 e^{y_1} + w_2 e^{y_2} = e^t, y_1 or y_2 as parameter."""
    K = mp.exp(t); D = mp.mpf(C[0][0]) * C[1][1] - mp.mpf(C[0][1]) ** 2
    def g(y, z):
        y, z = y - mu[0], z - mu[1]
        return mp.exp(-(C[1][1] * y * y - 2 * mp.mpf(C[0][1]) * y * z + C[0][0] * z * z) / (2 * D)) / (2 * mp.pi * mp.sqrt(D))
    if w[1] > 0:                                           # A = w_1 e^{y_1} from 0 to K, split at K/2
        f1 = lambda z: g(mp.log((K - w[1] * mp.exp(z)) / w[0]), z) / (K - w[1] * mp.exp(z))
        f2 = lambda y: g(y, mp.log((K - w[0] * mp.exp(y)) / w[1])) / (K - w[0] * mp.exp(y))
        z0, y0 = mp.log(K / (2 * w[1])), mp.log(K / (2 * w[0]))
        return mp.quad(f1, mp.linspace(z0 - 24, z0, 13)) + mp.quad(f2, mp.linspace(y0 - 24, y0, 13))
    f1 = lambda z: g(mp.log((K - w[1] * mp.exp(z)) / w[0]), z) / (K - w[1] * mp.exp(z))
    return mp.quad(f1, mp.linspace(t - 25, t + 15, 21))

if __name__ == "__main__":
    cases = {"unequal": ([0, 0], [[1, .15], [.15, .25]], [1, 1]),
             "tie": ([0, mp.mpf("0.2")], [[1, .3], [.3, 1]], [1, 1]),
             "tie, equal means": ([0, 0], [[1, .3], [.3, 1]], [1, 2]),
             "spread": ([0, 0], [[1, .2], [.2, mp.mpf("1.44")]], [1, -1])}
    for name, (mu, C, w) in cases.items():
        for t in (4, 7):
            d = density(mp.mpf(t), mu, C, w)
            print(f"{name:17s} t={t}", " ".join(f"{float(partial(N, mp.mpf(t), mu, C, w) / d - 1):+.1e}" for N in range(0, 13, 2)), flush=True)
