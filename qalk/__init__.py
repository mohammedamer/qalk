"""NumPy-compatible API plus degree-based trigonometric helpers."""

from numpy import *  # noqa: F401,F403
import numpy as _np
from numpy import __all__ as _numpy_all


def sind(x):
    """Return the sine of ``x`` where ``x`` is given in degrees."""
    return _np.sin(_np.deg2rad(x))


def cosd(x):
    """Return the cosine of ``x`` where ``x`` is given in degrees."""
    return _np.cos(_np.deg2rad(x))


def tand(x):
    """Return the tangent of ``x`` where ``x`` is given in degrees."""
    return _np.tan(_np.deg2rad(x))


def asind(x):
    """Return the inverse sine of ``x`` in degrees."""
    return _np.rad2deg(_np.arcsin(x))


def acosd(x):
    """Return the inverse cosine of ``x`` in degrees."""
    return _np.rad2deg(_np.arccos(x))


def atand(x):
    """Return the inverse tangent of ``x`` in degrees."""
    return _np.rad2deg(_np.arctan(x))


def arcsind(x):
    """Return the inverse sine of ``x`` in degrees."""
    return asind(x)


def arccosd(x):
    """Return the inverse cosine of ``x`` in degrees."""
    return acosd(x)


def arctand(x):
    """Return the inverse tangent of ``x`` in degrees."""
    return atand(x)


def arctan2d(y, x):
    """Return the quadrant-aware inverse tangent of ``y / x`` in degrees."""
    return _np.rad2deg(_np.arctan2(y, x))


def sci(x, n=3):
    """Format scalars or arrays using scientific notation with ``n`` significant figures."""
    if n < 1:
        raise ValueError("n must be at least 1")

    precision = n - 1

    if _np.isscalar(x):
        return f"{x:.{precision}e}"

    values = _np.asarray(x, dtype=float)
    formatter = {"float_kind": lambda value: f"{value:.{precision}e}"}
    return _np.array2string(values, formatter=formatter)


def s(x, n=3):
    """Short alias for ``sci`` for interactive use."""
    return sci(x, n=n)


__all__ = list(_numpy_all) + [
    "sind",
    "cosd",
    "tand",
    "asind",
    "acosd",
    "atand",
    "arcsind",
    "arccosd",
    "arctand",
    "arctan2d",
    "sci",
    "s",
]
