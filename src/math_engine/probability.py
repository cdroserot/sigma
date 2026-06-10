import math


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Factorial undefined for negative integers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def combinations(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return factorial(n) // (factorial(k) * factorial(n - k))


def binomial_pmf(n: int, k: int, p: float) -> float:
    """P(X = k) where X ~ Binomial(n, p)."""
    return combinations(n, k) * (p ** k) * ((1 - p) ** (n - k))


def binomial_cdf(n: int, k_max: int, p: float) -> float:
    """P(X <= k_max) where X ~ Binomial(n, p)."""
    return sum(binomial_pmf(n, k, p) for k in range(k_max + 1))


def poisson_pmf(k: int, lam: float) -> float:
    """P(X = k) where X ~ Poisson(lambda)."""
    return (lam ** k * math.exp(-lam)) / factorial(k)


def poisson_cdf(k_max: int, lam: float) -> float:
    """P(X <= k_max) where X ~ Poisson(lambda)."""
    return sum(poisson_pmf(k, lam) for k in range(k_max + 1))


def z_score(x: float, mu: float, sigma: float) -> float:
    return (x - mu) / sigma


def normal_pdf(x: float, mu: float = 0, sigma: float = 1) -> float:
    z = (x - mu) / sigma
    return (1 / (sigma * math.sqrt(2 * math.pi))) * math.exp(-0.5 * z ** 2)


def _erf(x: float) -> float:
    """Error function — Abramowitz & Stegun approximation 7.1.26 (|error| < 1.5e-7)."""
    p  =  0.3275911
    a1 =  0.254829592
    a2 = -0.284496736
    a3 =  1.421413741
    a4 = -1.453152027
    a5 =  1.061405429
    sign = 1 if x >= 0 else -1
    x = abs(x)
    t = 1.0 / (1.0 + p * x)
    y = 1.0 - (a1*t + a2*t**2 + a3*t**3 + a4*t**4 + a5*t**5) * math.exp(-x * x)
    return sign * y


def normal_cdf(x: float, mu: float = 0, sigma: float = 1) -> float:
    """Cumulative probability P(X <= x) for X ~ Normal(mu, sigma)."""
    z = (x - mu) / (sigma * math.sqrt(2))
    return 0.5 * (1.0 + _erf(z))
