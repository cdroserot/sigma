def mean(data: list[float]) -> float:
    return sum(data) / len(data)


def median(data: list[float]) -> float:
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2
    if n % 2 == 1:
        return float(sorted_data[mid])
    return (sorted_data[mid - 1] + sorted_data[mid]) / 2.0


def mode(data: list[float]) -> list[float] | str:
    freq: dict[float, int] = {}
    for x in data:
        freq[x] = freq.get(x, 0) + 1

    max_freq = max(freq.values())
    if max_freq == 1:
        return "No mode (all values are unique)"

    modes = sorted(k for k, v in freq.items() if v == max_freq)
    return modes
