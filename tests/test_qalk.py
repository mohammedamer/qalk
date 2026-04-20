import numpy as np

from qalk import arccosd, arcsind, arctan2d, cosd, sind, tand


def test_degree_trig_helpers():
    np.testing.assert_allclose(sind(30), 0.5)
    np.testing.assert_allclose(cosd(60), 0.5)
    np.testing.assert_allclose(tand(45), 1.0)


def test_inverse_degree_trig_helpers():
    np.testing.assert_allclose(arcsind(0.5), 30.0)
    np.testing.assert_allclose(arccosd(0.5), 60.0)
    np.testing.assert_allclose(arctan2d(1, 1), 45.0)


def test_numpy_symbols_are_re_exported():
    from qalk import array, pi

    values = array([0, 90, 180])
    np.testing.assert_allclose(values, np.array([0, 90, 180]))
    assert np.isclose(pi, np.pi)
