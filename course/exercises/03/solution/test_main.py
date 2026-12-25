"""Tests for lesson 3. They compare small hand-made samples and invented tables with the invented reference only."""

import numpy as np
import pytest
from scipy import stats

from course_support.reference import COLUMNS, make_reference
from main import (
    SAMPLE_ROWS,
    SAMPLE_SEED,
    compare_column,
    correlation_gaps,
    ks_distance,
    naive_stays,
    realism_report,
    shaped_stays,
)


def test_identical_samples_are_zero_apart():
    assert ks_distance(np.array([1, 2, 3]), np.array([3, 2, 1])) == 0.0


def test_samples_with_no_overlap_are_one_apart():
    assert ks_distance(np.array([1, 2]), np.array([3, 4])) == 1.0


def test_the_largest_gap_between_cumulative_shares():
    # At 2, half of the first sample is at most 2 and none of the second: a gap of 0.5, the largest.
    assert ks_distance(np.array([1, 2, 3, 4]), np.array([3, 4, 5, 6])) == 0.5


def test_ks_distance_matches_scipy():
    rng = np.random.default_rng(1)
    a, b = rng.normal(0, 1, 300), rng.normal(0.3, 1.2, 200)
    assert ks_distance(a, b) == pytest.approx(stats.ks_2samp(a, b).statistic)


def test_ks_distance_needs_values():
    with pytest.raises(ValueError, match="Both samples need values"):
        ks_distance(np.array([]), np.array([1.0]))


def test_same_shape_passes_and_a_shifted_shape_fails():
    rng = np.random.default_rng(2)
    reference = rng.exponential(40, 2000)
    same = compare_column(rng.exponential(40, 1000), reference)
    shifted = compare_column(rng.exponential(40, 1000) + 20, reference)
    assert set(same) == {"distance", "p_value", "same_shape"}
    assert same["same_shape"] and not shifted["same_shape"]
    assert shifted["distance"] > same["distance"]
    assert same["p_value"] == round(same["p_value"], 3)


def test_a_table_has_no_correlation_gap_with_itself():
    reference = make_reference(500)
    gaps = correlation_gaps(reference, reference)
    assert list(gaps) == [
        "guests ~ nights",
        "guests ~ lead_time_days",
        "guests ~ price_per_night",
        "nights ~ lead_time_days",
        "nights ~ price_per_night",
        "lead_time_days ~ price_per_night",
    ]
    assert set(gaps.values()) == {0.0}


def test_the_reference_is_realistic_against_itself():
    reference = make_reference()
    report = realism_report(reference, reference)
    assert report["realistic"] and report["failures"] == []
    assert list(report["columns"]) == list(COLUMNS)


def test_the_naive_generator_fails_and_names_why():
    reference = make_reference()
    report = realism_report(naive_stays(SAMPLE_ROWS, np.random.default_rng(SAMPLE_SEED)), reference)
    assert not report["realistic"]
    assert report["columns"]["guests"]["same_shape"]
    assert report["failures"][0] == "nights: shape differs (p = 0.0)"
    assert "nights ~ lead_time_days: correlation off by 0.625" in report["failures"]


def test_the_shaped_generator_passes():
    reference = make_reference()
    report = realism_report(shaped_stays(SAMPLE_ROWS, np.random.default_rng(SAMPLE_SEED), reference), reference)
    assert report["realistic"], report["failures"]
