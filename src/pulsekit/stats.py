"""Basic descriptive and engagement statistics."""
from math import sqrt
from typing import Iterable, List


def _values(values: Iterable[float]) -> List[float]:
    result = [float(value) for value in values]
    if not result:
        raise ValueError("values must not be empty")
    return result


def mean(values: Iterable[float]) -> float:
    """Return the arithmetic mean of values."""
    data = _values(values)
    return sum(data) / len(data)


def median(values: Iterable[float]) -> float:
    """Return the middle value (or mean of the two middle values)."""
    data = sorted(_values(values))
    middle = len(data) // 2
    return data[middle] if len(data) % 2 else (data[middle - 1] + data[middle]) / 2


def stdev(values: Iterable[float]) -> float:
    """Return sample standard deviation; a singleton has zero spread."""
    data = _values(values)
    if len(data) < 2:
        return 0.0
    average = sum(data) / len(data)
    return sqrt(sum((item - average) ** 2 for item in data) / (len(data) - 1))


def ewma(values: Iterable[float], alpha: float) -> float:
    """Return the final exponentially weighted moving average."""
    data = _values(values)
    if not 0 < alpha <= 1:
        raise ValueError("alpha must be in (0, 1]")
    result = data[0]
    for item in data[1:]:
        result = alpha * item + (1 - alpha) * result
    return result


def percentile(values: Iterable[float], percentile: float) -> float:
    """Return a linearly interpolated percentile in [0, 100]."""
    data = sorted(_values(values))
    if not 0 <= percentile <= 100:
        raise ValueError("percentile must be in [0, 100]")
    position = (len(data) - 1) * percentile / 100
    lower = int(position)
    upper = min(lower + 1, len(data) - 1)
    return data[lower] + (data[upper] - data[lower]) * (position - lower)


def z_score(value: float, values: Iterable[float]) -> float:
    """Return a sample z-score, or zero when spread is zero."""
    data = _values(values)
    spread = stdev(data)
    return 0.0 if spread == 0 else (float(value) - mean(data)) / spread


def growth_rate(previous: float, current: float) -> float:
    """Return relative growth (current - previous) / previous."""
    if previous == 0:
        raise ValueError("previous must be non-zero")
    return (float(current) - float(previous)) / float(previous)


def engagement_rate(likes: float, comments: float, shares: float, impressions: float) -> float:
    """Return interactions per impression, or zero for no impressions."""
    if impressions < 0:
        raise ValueError("impressions must be non-negative")
    return 0.0 if impressions == 0 else (likes + comments + shares) / impressions


def trimmed_mean(values: Iterable[float], proportion: float) -> float:
    """Return the mean after removing equal tails from sorted values."""
    data = sorted(_values(values))
    if not data:
        raise ValueError("trimmed_mean requires at least one value")
    if not 0 <= proportion < 0.5:
        raise ValueError("proportion must be in [0, 0.5)")
    count = int(len(data) * proportion)
    retained = data[count:len(data) - count] if count else data
    return sum(retained) / len(retained)


def weighted_mean(values: Iterable[float], weights: Iterable[float]) -> float:
    """Return the arithmetic mean weighted by corresponding weights."""
    data, factors = _values(values), _values(weights)
    if not data:
        raise ValueError("weighted_mean requires at least one value")
    if len(data) != len(factors):
        raise ValueError("values and weights must have equal lengths")
    total = sum(factors)
    if total == 0:
        raise ValueError("weights must have a nonzero sum")
    return sum(value * weight for value, weight in zip(data, factors)) / total


def harmonic_mean(values: Iterable[float]) -> float:
    """Return the harmonic mean of positive values."""
    data = _values(values)
    if not data:
        raise ValueError("harmonic_mean requires at least one value")
    if any(value <= 0 for value in data):
        raise ValueError("harmonic_mean requires positive values")
    return len(data) / sum(1 / value for value in data)


def geometric_mean(values: Iterable[float]) -> float:
    """Return the geometric mean of nonnegative values."""
    from math import exp, log

    data = _values(values)
    if not data:
        raise ValueError("geometric_mean requires at least one value")
    if any(value < 0 for value in data):
        raise ValueError("geometric_mean requires nonnegative values")
    if any(value == 0 for value in data):
        return 0.0
    return exp(sum(log(value) for value in data) / len(data))


def variance(values: Iterable[float], sample: bool = True) -> float:
    """Return sample variance by default, or population variance."""
    data = _values(values)
    minimum = 2 if sample else 1
    if len(data) < minimum:
        raise ValueError("insufficient values for requested variance")
    center = sum(data) / len(data)
    return sum((value - center) ** 2 for value in data) / (len(data) - 1 if sample else len(data))


def rolling_mean(values: Iterable[float], window: int) -> List[float]:
    """Return the mean of each complete, consecutive window."""
    items = _values(values)
    if not isinstance(window, int) or isinstance(window, bool) or window <= 0:
        raise ValueError("window must be a positive integer")
    if window > len(items):
        raise ValueError("window cannot exceed the number of values")
    total = sum(items[:window])
    result = [total / window]
    for index in range(window, len(items)):
        total += items[index] - items[index - window]
        result.append(total / window)
    return result


def rolling_median(values: Iterable[float], window: int) -> List[float]:
    """Return the median of each complete, consecutive window."""
    items = _values(values)
    if not isinstance(window, int) or isinstance(window, bool) or window <= 0:
        raise ValueError("window must be a positive integer")
    if window > len(items):
        raise ValueError("window cannot exceed the number of values")
    result = []
    for start in range(len(items) - window + 1):
        result.append(median(items[start:start + window]))
    return result


def rolling_stdev(values: Iterable[float], window: int) -> List[float]:
    """Return sample standard deviations for each complete rolling window."""
    data = _values(values)
    if window <= 0 or window > len(data):
        raise ValueError("window must be positive and no larger than the number of values")
    return [stdev(data[i:i + window]) for i in range(len(data) - window + 1)]


def cumulative_sum(values: Iterable[float]) -> List[float]:
    """Return the running totals of values."""
    total = 0.0
    result = []
    for value in values:
        total += value
        result.append(total)
    return result


def cumulative_mean(values: Iterable[float]) -> List[float]:
    """Return the running mean of each nonempty prefix."""
    total = 0.0
    result = []
    for count, value in enumerate(values, 1):
        total += value
        result.append(total / count)
    return result


def percentile_rank(values: Iterable[float], value: float) -> float:
    """Return the percentage of observations less than or equal to value."""
    data = _values(values)
    if not data:
        raise ValueError("percentile rank requires at least one value")
    return 100.0 * sum(item <= value for item in data) / len(data)


def iqr(values: Iterable[float]) -> float:
    """Return the interquartile range of values."""
    data = _values(values)
    if not data:
        raise ValueError("interquartile range requires at least one value")
    return percentile(data, 75) - percentile(data, 25)


def covariance(left: Iterable[float], right: Iterable[float]) -> float:
    """Return the sample covariance of paired values."""
    x, y = _values(left), _values(right)
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("covariance requires equal-length inputs with at least two values")
    x_mean, y_mean = mean(x), mean(y)
    return sum((a - x_mean) * (b - y_mean) for a, b in zip(x, y)) / (len(x) - 1)


def pearson_correlation(left: Iterable[float], right: Iterable[float]) -> float:
    """Return the Pearson correlation coefficient for paired values."""
    x, y = _values(left), _values(right)
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("correlation requires equal-length inputs with at least two values")
    sx, sy = stdev(x), stdev(y)
    if sx == 0 or sy == 0:
        raise ValueError("correlation is undefined for zero-variance inputs")
    return covariance(x, y) / (sx * sy)


def compound_growth_rate(start: float, end: float, periods: int) -> float:
    """Return the compound per-period growth rate."""
    if start <= 0 or end <= 0 or periods <= 0:
        raise ValueError("start, end, and periods must be positive")
    return (end / start) ** (1 / periods) - 1


def median_absolute_deviation(values: Iterable[float]) -> float:
    """Return the median absolute deviation from the median."""
    data = _values(values)
    if not data:
        raise ValueError("values must not be empty")
    center = median(data)
    return median([abs(value - center) for value in data])
