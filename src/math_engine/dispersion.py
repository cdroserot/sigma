import math
from .central import mean, median


def data_range(data: list[float]) -> float:
    return max(data) - min(data)


def variance(data: list[float], sample: bool = True) -> float:
    mu = mean(data)
    n = len(data)
    ss = sum((x - mu) ** 2 for x in data)
    return ss / (n - 1) if sample else ss / n


def std_dev(data: list[float], sample: bool = True) -> float:
    return math.sqrt(variance(data, sample))


def mad(data: list[float]) -> float:
    mu = mean(data)
    return sum(abs(x - mu) for x in data) / len(data)


def percentile(data: list[float], p: float) -> float:
    """Linear interpolation percentile (0 <= p <= 100)."""
    sorted_data = sorted(data)
    n = len(sorted_data)
    if n == 1:
        return float(sorted_data[0])
    index = p / 100 * (n - 1)
    lower = int(index)
    upper = min(lower + 1, n - 1)
    fraction = index - lower
    return sorted_data[lower] + fraction * (sorted_data[upper] - sorted_data[lower])


def quartiles(data: list[float]) -> dict[str, float]:
    return {
        "Q1": percentile(data, 25),
        "Q2": percentile(data, 50),
        "Q3": percentile(data, 75),
    }


def iqr(data: list[float]) -> float:
    q = quartiles(data)
    return q["Q3"] - q["Q1"]
