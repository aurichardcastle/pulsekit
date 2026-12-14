import math
import pytest
from pulsekit import stats


def test_mean(): assert stats.mean([1, 2, 3]) == 2

def test_mean_generator(): assert stats.mean(x for x in [2, 4]) == 3

def test_mean_empty():
    with pytest.raises(ValueError): stats.mean([])

def test_median_odd(): assert stats.median([9, 1, 3]) == 3

def test_median_even(): assert stats.median([1, 4, 2, 3]) == 2.5

def test_stdev_sample(): assert stats.stdev([1, 2, 3]) == 1

def test_stdev_single(): assert stats.stdev([5]) == 0

def test_ewma(): assert stats.ewma([0, 10], .5) == 5

def test_ewma_alpha_one(): assert stats.ewma([1, 7], 1) == 7

def test_ewma_empty():
    with pytest.raises(ValueError): stats.ewma([], .5)

def test_ewma_alpha_zero():
    with pytest.raises(ValueError): stats.ewma([1], 0)

def test_percentile_midpoint(): assert stats.percentile([0, 10], 25) == 2.5

def test_percentile_endpoints(): assert (stats.percentile([4, 8], 0), stats.percentile([4, 8], 100)) == (4, 8)

def test_percentile_invalid():
    with pytest.raises(ValueError): stats.percentile([1], 101)

def test_z_score(): assert stats.z_score(3, [1, 2, 3]) == 1

def test_z_score_zero_spread(): assert stats.z_score(9, [2, 2]) == 0

def test_growth_positive(): assert stats.growth_rate(4, 6) == .5

def test_growth_zero_baseline():
    with pytest.raises(ValueError): stats.growth_rate(0, 2)

def test_engagement(): assert stats.engagement_rate(2, 3, 5, 100) == .1

def test_engagement_zero_impressions(): assert stats.engagement_rate(2, 3, 5, 0) == 0

def test_engagement_negative_impressions():
    with pytest.raises(ValueError): stats.engagement_rate(0, 0, 0, -1)


def test_trimmed_mean():
    from pulsekit.stats import trimmed_mean
    assert trimmed_mean([1, 2, 3, 100], 0.25) == 2.5


def test_trimmed_mean_invalid():
    import pytest
    from pulsekit.stats import trimmed_mean
    with pytest.raises(ValueError):
        trimmed_mean([], 0.1)
    with pytest.raises(ValueError):
        trimmed_mean([1, 2], 0.5)


def test_weighted_mean():
    from pulsekit.stats import weighted_mean
    assert weighted_mean([1, 3], [1, 3]) == 2.5


def test_weighted_mean_invalid():
    import pytest
    from pulsekit.stats import weighted_mean
    with pytest.raises(ValueError):
        weighted_mean([1], [])
    with pytest.raises(ValueError):
        weighted_mean([1, 2], [1])
    with pytest.raises(ValueError):
        weighted_mean([1], [0])


def test_harmonic_mean():
    from pulsekit.stats import harmonic_mean
    assert harmonic_mean([1, 2, 4]) == 12 / 7


def test_harmonic_mean_invalid():
    import pytest
    from pulsekit.stats import harmonic_mean
    with pytest.raises(ValueError):
        harmonic_mean([])
    with pytest.raises(ValueError):
        harmonic_mean([1, 0])


def test_geometric_mean():
    from pulsekit.stats import geometric_mean
    assert geometric_mean([1, 4, 16]) == 4
    assert geometric_mean([0, 4]) == 0


def test_geometric_mean_invalid():
    import pytest
    from pulsekit.stats import geometric_mean
    with pytest.raises(ValueError):
        geometric_mean([])
    with pytest.raises(ValueError):
        geometric_mean([1, -1])


def test_variance_sample_and_population():
    from pulsekit.stats import variance
    assert variance([1, 2, 3]) == 1
    assert variance([1, 2, 3], sample=False) == 2 / 3


def test_variance_minimum_values():
    import pytest
    from pulsekit.stats import variance
    with pytest.raises(ValueError):
        variance([1])
    assert variance([1], sample=False) == 0
    with pytest.raises(ValueError):
        variance([], sample=False)


from pulsekit.stats import rolling_mean


def test_rolling_mean():
    assert rolling_mean([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5]


def test_rolling_mean_invalid_window():
    import pytest
    with pytest.raises(ValueError):
        rolling_mean([1, 2], 0)
    with pytest.raises(ValueError):
        rolling_mean([1], 2)


from pulsekit.stats import rolling_median


def test_rolling_median():
    assert rolling_median([4, 1, 3, 2], 3) == [3, 2]
    assert rolling_median([1, 4, 2], 2) == [2.5, 3]


def test_rolling_median_invalid_window():
    import pytest
    with pytest.raises(ValueError):
        rolling_median([1, 2], 0)


def test_rolling_stdev():
    from pulsekit.stats import rolling_stdev
    assert rolling_stdev([1, 2, 3, 4], 2) == [pytest.approx(2 ** 0.5 / 2), pytest.approx(2 ** 0.5 / 2), pytest.approx(2 ** 0.5 / 2)]


def test_rolling_stdev_invalid_window():
    from pulsekit.stats import rolling_stdev
    with pytest.raises(ValueError):
        rolling_stdev([1, 2], 0)


def test_cumulative_sum():
    from pulsekit.stats import cumulative_sum
    assert cumulative_sum([1, -2, 4]) == [1.0, -1.0, 3.0]


def test_cumulative_sum_empty():
    from pulsekit.stats import cumulative_sum
    assert cumulative_sum([]) == []


def test_cumulative_mean():
    from pulsekit.stats import cumulative_mean
    assert cumulative_mean([2, 4, 3]) == [2.0, 3.0, 3.0]


def test_cumulative_mean_empty():
    from pulsekit.stats import cumulative_mean
    assert cumulative_mean([]) == []


def test_percentile_rank():
    from pulsekit.stats import percentile_rank
    assert percentile_rank([1, 2, 2, 4], 2) == 75.0
    assert percentile_rank([1, 2, 2, 4], 0) == 0.0
    assert percentile_rank([1, 2, 2, 4], 5) == 100.0


def test_percentile_rank_empty():
    from pulsekit.stats import percentile_rank
    with pytest.raises(ValueError):
        percentile_rank([], 1)


def test_iqr():
    from pulsekit.stats import iqr
    assert iqr([1, 2, 3, 4]) == 1.5


def test_iqr_empty():
    from pulsekit.stats import iqr
    with pytest.raises(ValueError):
        iqr([])


def test_covariance():
    from pulsekit.stats import covariance

    assert covariance([1, 2, 3], [2, 4, 6]) == 2


def test_covariance_invalid_inputs():
    import pytest
    from pulsekit.stats import covariance

    with pytest.raises(ValueError):
        covariance([1], [1])
    with pytest.raises(ValueError):
        covariance([1, 2], [1])


def test_pearson_correlation():
    from pulsekit.stats import pearson_correlation

    assert pearson_correlation([1, 2, 3], [2, 4, 6]) == 1
    assert pearson_correlation([1, 2, 3], [6, 4, 2]) == -1


def test_pearson_correlation_invalid_inputs():
    import pytest
    from pulsekit.stats import pearson_correlation

    with pytest.raises(ValueError):
        pearson_correlation([1], [1])
    with pytest.raises(ValueError):
        pearson_correlation([1, 2], [1])
    with pytest.raises(ValueError):
        pearson_correlation([1, 1], [2, 3])


def test_compound_growth_rate():
    from pulsekit.stats import compound_growth_rate

    assert compound_growth_rate(100, 121, 2) == 0.10000000000000009


def test_compound_growth_rate_invalid_inputs():
    import pytest
    from pulsekit.stats import compound_growth_rate

    for args in ((0, 10, 2), (10, 0, 2), (10, 20, 0)):
        with pytest.raises(ValueError):
            compound_growth_rate(*args)


from pulsekit.stats import median_absolute_deviation


def test_median_absolute_deviation():
    assert median_absolute_deviation([1, 1, 2, 2, 4, 6, 9]) == 1


def test_median_absolute_deviation_even():
    assert median_absolute_deviation([1, 2, 3, 4]) == 1


def test_median_absolute_deviation_empty():
    import pytest
    with pytest.raises(ValueError):
        median_absolute_deviation([])
