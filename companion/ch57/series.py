"""Opening puzzle of chapter 57: one phantom, 100 images, two honest noise measurements that disagree.

    python companion/ch57/series.py

Every image is simulated: signal 1000, noise 10 in each part of a pixel, and one factor
(standard deviation 1.73 %), new in every image, that multiplies the whole image: signal and noise,
as a change of the receiver gain does.
"""
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import publish, write_csv, write_output  # noqa: E402

N, IMAGES = 64, 100
SIGNAL, SIGMA = 1000.0, 10.0
COMMON = 0.0173                       # relative, one value per image
LIMIT = 80.0
BOTTLE, TUBE = (32, 26, 20), (32, 55, 4.6)         # row, column, radius in pixels
SIDES = (1, 2, 3, 4, 5, 7, 10, 14, 20)


def disc(place):
    r, c, radius = place
    y, x = np.mgrid[:N, :N]
    return (y - r)**2 + (x - c)**2 <= radius**2


def square(side):
    """side x side pixels in the middle of the bottle."""
    a, b = BOTTLE[0] - side // 2, BOTTLE[1] - side // 2
    return slice(a, a + side), slice(b, b + side)


def images(seed, common=COMMON, count=IMAGES, signal_only=False):
    rng = np.random.default_rng(seed)
    body = SIGNAL * (disc(BOTTLE) | disc(TUBE))
    factor = 1 + common * rng.standard_normal(count)
    noise = rng.standard_normal((2, count, N, N)) * SIGMA
    if signal_only:                                    # a change before the receiver, for example of the pulse
        return np.hypot(factor[:, None, None] * body + noise[0], noise[1])
    return np.abs(factor)[:, None, None] * np.hypot(body + noise[0], noise[1])


# [start: three]
def two_images(first, second, side=20):
    """SNR of one image from the difference of two equal images."""
    a, b = first[square(side)], second[square(side)]
    return np.sqrt(2) * (a.mean() + b.mean()) / 2 / (a - b).std(ddof=1)


def fluctuation(series, side=1):
    """Relative fluctuation, from image to image, of the mean of a square region."""
    mean = series[(slice(None), *square(side))].mean(axis=(1, 2))
    return mean.std(ddof=1) / mean.mean()
# [end: three]


def empty():
    """Pixels far from bottle and tube."""
    return ~(disc((*BOTTLE[:2], 24)) | disc((*TUBE[:2], 8)))


def moves_together(series):
    """Correlation, through the series, of the mean of the bottle and the mean of the empty background."""
    return np.corrcoef(series[(slice(None), *square(20))].mean(axis=(1, 2)), series[:, empty()].mean(axis=1))[0, 1]


def background(image):
    return image[2:62, 0:4].std(ddof=1) / np.sqrt(2 - np.pi / 2)


def expected(side, common=COMMON):
    return np.sqrt((SIGMA / SIGNAL / side)**2 + common**2)


def with_tube(series):
    """The middle pixel divided by the mean of the tube in the same image."""
    r = series[:, BOTTLE[0], BOTTLE[1]] / series[:, disc(TUBE)].mean(axis=1)
    return r.mean() / r.std(ddof=1)


def without_trend(series):
    p = series[:, BOTTLE[0], BOTTLE[1]]
    k = np.arange(len(p))
    rest = p - np.polyval(np.polyfit(k, p, 1), k)
    return p.mean() / rest.std(ddof=2)


def summary(seed):
    s = images(seed)
    return np.array([two_images(s[0], s[1]), 1 / fluctuation(s), 1 / fluctuation(s, 20), with_tube(s)])


def typical_seed(count=200):
    """The series closest to the medians of `count` series: an ordinary one, not a lucky one."""
    all_ = np.array([summary(k) for k in range(count)])
    middle = np.median(all_, axis=0)
    return int(np.argmin((((all_ - middle) / all_.std(axis=0))**2).sum(axis=1))), middle, all_.std(axis=0), (all_[:, 3] >= 92).mean()


def main():
    seed, middle, spread, share = typical_seed()
    s = images(seed)
    a, b = s[0][square(20)], s[1][square(20)]
    pairs = np.array([two_images(s[k], s[k + 1]) for k in range(0, IMAGES, 2)])
    others = [1 / (s[:, r, c].std(ddof=1) / s[:, r, c].mean()) for r, c in
              ((25, 20), (25, 32), (39, 20), (39, 32), (32, 14), (32, 38), (20, 26), (44, 26), (28, 23))]
    fixed = images(seed, common=0.0)
    new = images(seed + 1)
    m = s[(slice(None), *square(20))].mean(axis=(1, 2))
    gain = [moves_together(images(k)) for k in range(300, 320)]
    pulse = [moves_together(images(k, signal_only=True)) for k in range(300, 320)]
    lines = [f"seed {seed} (nearest to the medians of 200 series)",
             f"medians  two images {middle[0]:.1f}  pixel {middle[1]:.1f}  region 400 {middle[2]:.1f}  with tube {middle[3]:.1f}",
             f"spread   two images {spread[0]:.1f}  pixel {spread[1]:.1f}  region 400 {spread[2]:.1f}  with tube {spread[3]:.1f}",
             f"with tube at least 92 (demand 80 with two doubts of 7 %): {100 * share:.0f} % of the series",
             "", f"mean of 400 pixels: image 1 {a.mean():.1f}, image 2 {b.mean():.1f}; s.d. of difference {(a - b).std(ddof=1):.2f}",
             f"SNR two images (1, 2)      {two_images(s[0], s[1]):.1f}",
             f"SNR background, image 1    {a.mean() / background(s[0]):.1f}",
             f"SNR two images, 50 pairs   {pairs.mean():.1f}, smallest {pairs.min():.1f}, largest {pairs.max():.1f}",
             f"middle pixel: mean {s[:, 32, 26].mean():.1f}, s.d. {s[:, 32, 26].std(ddof=1):.2f}, SNR {1 / fluctuation(s):.1f}",
             f"without straight trend     {without_trend(s):.1f}",
             f"nine other pixels          {min(others):.1f} to {max(others):.1f}",
             f"pixel / tube ({disc(TUBE).sum()} pixels)   {with_tube(s):.1f}",
             f"empty background, {empty().sum()} pixels: correlation with the bottle {moves_together(s):.2f}; if only the signal "
             f"is multiplied {moves_together(images(seed, signal_only=True)):.2f}",
             f"range in 20 series: {min(gain):.2f} to {max(gain):.2f}; signal only {min(pulse):.2f} to {max(pulse):.2f}",
             f"new series (seed {seed + 1}, the next one), pixel / tube {with_tube(new):.1f}, pixel alone {1 / fluctuation(new):.1f}",
             f"means above the average of the series: {(m > m.mean()).sum()} of {IMAGES}; from {m.min() / m.mean():.3f} to {m.max() / m.mean():.3f}",
             f"predicted for 400 pixels if shared: root of {100 * fluctuation(s):.2f}^2 - {100 / two_images(s[0], s[1]):.2f}^2 = "
             f"{math.sqrt((100 * fluctuation(s))**2 - (100 / two_images(s[0], s[1]))**2):.2f} %",
             f"same series, common factor removed: pixel {1 / fluctuation(fixed):.1f}, region {100 * fluctuation(fixed, 20):.3f} %",
             "", "side  pixels  measured %  random only %  model %"]
    rows = []
    for m in SIDES:
        f = fluctuation(s, m)
        rows.append((m * m, 100 * f, 100 * fluctuation(s, 1) / m, 100 * expected(m)))
        lines.append(f"{m:4d}  {m * m:6d}  {100 * f:10.3f}  {rows[-1][2]:13.3f}  {rows[-1][3]:7.3f}")
    write_output(__file__, "a_series", lines)
    write_csv("ch57-region.csv", ("n", "measured", "random", "model"), rows)
    write_csv("ch57-trace.csv", ("k", "pixel", "region"),
              [(k + 1, s[k, 32, 26], s[k][square(20)].mean()) for k in range(IMAGES)])
    np.savetxt(os.path.join(os.path.dirname(os.path.abspath(__file__)), "expected", "seed.txt"), [seed], fmt="%d")

    def rec(value, unit, note):
        return dict(value=value, unit=unit, note=note, tag="computed", source="companion/ch57/series.py", retrieved="2026-12-24")
    publish("ch57", {
        "snr_two_images": rec(round(two_images(s[0], s[1]), 1), "", "image SNR (mean over noise inside one image): simulated bottle, difference of images 1 and 2, 400 pixels"),
        "snr_pixel_series": rec(round(1 / fluctuation(s), 1), "", "temporal SNR, tSNR (mean over fluctuation from image to image): same series, middle pixel through 100 images"),
        "region_fluctuation": rec(round(100 * fluctuation(s, 20), 2), "%", "mean of 400 pixels through the 100 images"),
        "snr_with_reference_tube": rec(round(with_tube(s), 1), "", "temporal SNR of the middle pixel divided by the tube in the same image; found on this series, not yet an acceptance"),
        "snr_with_reference_tube_new_series": rec(round(with_tube(new), 1), "", "the same, rule written first, next simulated series"),
        "background_correlation": rec(round(float(moves_together(s)), 2), "", "means of bottle and empty background through the series, factor on signal and noise"),
        "temporal_snr_acceptance_limit": rec(92.0, "", "demand 80 plus two standard uncertainties of 7.1 %, rounded up; one pixel through 100 images"),
        "snr_limit": rec(LIMIT, "", "temporal SNR: the group's own demand for following a signal from image to image; no value of a standard"),
        "snr_acceptance_limit": rec(86.0, "", "image SNR: demand 80 plus two standard uncertainties of 3.5 %, rounded up; for the two-image method with 400 pixels"),
        "plan_order": rec(["question", "limit", "allowed doubt", "instrument", "trial with a known answer", "record"], "", "order of a measurement plan"),
    })


if __name__ == "__main__":
    main()
