"""Chapter 46: the test of lesson j itself, tested. It runs for some minutes.

    python companion/ch46/calibrate.py

100 oranges with the spot of Hadi's drawing and 100 without. In each: find the deepest place of picture A, erase it in
picture B, make 100 new files from that object, take the limit, give the verdict. No step looks at the drawing.
"""
import numpy as np

import iterate as it


def main(n=100):
    m, beta, out = it.Machine(), it.read("ch46", "orange_beta"), []
    for name, shapes, seed in (("with spot 0.13", it.spot(), 22), ("without spot", [], 21)):
        d = m.data(it.orange() + shapes) + m.noise(np.random.default_rng(seed), n)
        a, b = it.depths(it.first_enough(m, d)[0]), it.pictures(it.edges(m, d, beta))
        rng, called, right, values = np.random.default_rng(seed + 10), 0, 0, []
        for i in range(n):
            c = int(a[i].argmax())
            e = m.noise(rng, 100)
            base = m.forward(it.erased(b[i], it.PLACES[c]))
            x = it.depths(it.first_enough(m, base + e)[0])
            if a[i, c] <= np.quantile(x.max(1), .95):
                continue
            called += 1
            right += np.hypot(it.PLACES[c][0] - it.SPOT[0], it.PLACES[c][1] - it.SPOT[1]) < .005
            y = it.depths(it.first_enough(m, base + m.data(it.spot(it.PLACES[c])) + e)[0])
            off = x[:, c].mean()
            values.append((a[i, c] - off) * it.SPOT_DEPTH / (y[:, c].mean() - off))
        out.append(f"{n} oranges {name}: verdict 'spot' in {called}, at the right place in {right}; "
                   f"estimated depth of these {np.mean(values):.3f} +- {np.std(values):.3f}")
    it.write_output(__file__, "calibrate", out)


if __name__ == "__main__":
    main()
