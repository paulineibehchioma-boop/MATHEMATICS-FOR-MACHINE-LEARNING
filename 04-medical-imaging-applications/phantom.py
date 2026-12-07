"""A synthetic head-like test image (the modified Shepp-Logan phantom) built from ellipses.

Using a synthetic phantom means the notebooks need no downloaded data, and the exact
ground truth (the masks of each structure) is known, which is what makes it possible to
measure errors precisely.
"""
import numpy as np

# (additive intensity, semi-axis a, semi-axis b, centre x, centre y, rotation in degrees)
# values follow the commonly used "modified" Shepp-Logan definition
_ELLIPSES = [
    (1.00, 0.6900, 0.9200, 0.00, 0.0000, 0),
    (-0.80, 0.6624, 0.8740, 0.00, -0.0184, 0),
    (-0.20, 0.1100, 0.3100, 0.22, 0.0000, -18),
    (-0.20, 0.1600, 0.4100, -0.22, 0.0000, 18),
    (0.10, 0.2100, 0.2500, 0.00, 0.3500, 0),
    (0.10, 0.0460, 0.0460, 0.00, 0.1000, 0),
    (0.10, 0.0460, 0.0460, 0.00, -0.1000, 0),
    (0.10, 0.0460, 0.0230, -0.08, -0.6050, 0),
    (0.10, 0.0230, 0.0230, 0.00, -0.6060, 0),
    (0.10, 0.0230, 0.0460, 0.06, -0.6050, 0),
]


def _ellipse_mask(n, a, b, x0, y0, phi_deg):
    ys, xs = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]
    ys = -ys                                       # y axis pointing up
    phi = np.deg2rad(phi_deg)
    xr = (xs - x0) * np.cos(phi) + (ys - y0) * np.sin(phi)
    yr = -(xs - x0) * np.sin(phi) + (ys - y0) * np.cos(phi)
    return (xr / a) ** 2 + (yr / b) ** 2 <= 1


def shepp_logan(n=256):
    """Return the phantom as an (n, n) float array scaled to [0, 1]."""
    img = np.zeros((n, n))
    for value, a, b, x0, y0, phi in _ELLIPSES:
        img[_ellipse_mask(n, a, b, x0, y0, phi)] += value
    return np.clip(img, 0, None) / img.max()


def lesion_mask(n=256, centre=(0.25, 0.3), radius=0.05):
    """Boolean mask of a small circular 'lesion' (centre in the [-1, 1] image coordinates)."""
    return _ellipse_mask(n, radius, radius, centre[0], centre[1], 0)


def skull_mask(n=256):
    """Boolean mask of everything inside the outer ellipse (the 'head')."""
    return _ellipse_mask(n, *_ELLIPSES[0][1:])
