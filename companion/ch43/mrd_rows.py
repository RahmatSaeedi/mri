"""Chapter 43: the readouts of the test object in the open raw-data format MRD (ISMRMRD).

    pip install ismrmrd h5py            # in an environment of its own; the other programs do not need it
    python companion/ch43/mrd_rows.py   # writes, reads back and reconstructs from the labels alone

Without the package the program says so and stops; the text of the chapter prints its result.
"""
import os
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive import D, FOV, N, difference, find_marker, image, readouts  # noqa: E402
from bookdata import write_output  # noqa: E402


# [start: row]
def labelled(ismrmrd, samples, n, z, start_us, purpose=None):
    """One readout with the labels that chapter 44 needs. samples: [channel, sample], complex."""
    a = ismrmrd.Acquisition.from_array(samples.astype(np.complex64))
    a.scan_counter = n                                  # running number: a gap shows a loss
    a.idx.kspace_encode_step_1 = 0 if purpose else n    # place in k-space, from the sequencer
    a.center_sample = samples.shape[1] // 2             # sample at k = 0
    a.sample_time_us = 50.0
    a.acquisition_time_stamp = int(start_us)            # instant in the body
    a.position[:] = (0.0, 0.0, z)                       # centre of the slice (mm)
    a.phase_dir[:], a.read_dir[:], a.slice_dir[:] = (1, 0, 0), (0, 1, 0), (0, 0, -1)     # read x phase
    if purpose == "noise":
        a.set_flag(ismrmrd.ACQ_IS_NOISE_MEASUREMENT)
    return a
# [end: row]


def header(ismrmrd):
    x = ismrmrd.xsd
    size, fov = x.matrixSizeType(x=N, y=N, z=1), x.fieldOfViewMm(x=FOV, y=FOV, z=5.0)
    space = x.encodingSpaceType(matrixSize=size, fieldOfView_mm=fov)
    limits = x.encodingLimitsType(kspace_encoding_step_1=x.limitType(minimum=0, maximum=N - 1, center=N // 2))
    e = x.encodingType(encodedSpace=space, reconSpace=space, encodingLimits=limits, trajectory=x.trajectoryType("cartesian"))
    h = x.ismrmrdHeader(experimentalConditions=x.experimentalConditionsType(H1resonanceFrequency_Hz=2128874), encoding=[e])
    return h.toXML()


def read_image(ismrmrd, path):
    """Only what is in the file: noise apart, every readout to its number, missing numbers reported."""
    f = ismrmrd.Dataset(path, "/dataset", create_if_needed=False)
    lim = ismrmrd.xsd.CreateFromDocument(f.read_xml_header()).encoding[0].encodingLimits.kspace_encoding_step_1
    s, there, noise = np.zeros((N, N), complex), set(), 0
    for k in range(f.number_of_acquisitions()):
        a = f.read_acquisition(k)
        if a.is_flag_set(ismrmrd.ACQ_IS_NOISE_MEASUREMENT):
            noise += 1
            continue
        s[a.idx.kspace_encode_step_1] = a.data[0]
        there.add(a.idx.kspace_encode_step_1)
    f.close()
    return image(s), sorted(set(range(lim.minimum, lim.maximum + 1)) - there), noise


def main():
    try:
        import ismrmrd
        import ismrmrd.xsd
    except ImportError:
        sys.exit("package ismrmrd is not installed: see the first lines of this file")
    s, order = readouts(), np.random.default_rng(1).permutation(N)           # sent in any order
    out = []
    with tempfile.TemporaryDirectory() as folder:
        for name, lost in (("complete", ()), ("readout 28 not stored", (28,))):
            path = os.path.join(folder, name.replace(" ", "_") + ".h5")
            f = ismrmrd.Dataset(path, "/dataset")
            f.write_xml_header(header(ismrmrd))
            f.append_acquisition(labelled(ismrmrd, np.zeros((1, N)), 0, 20., 0, "noise"))
            for n in order:
                if n not in lost:
                    f.append_acquisition(labelled(ismrmrd, s[None, n], int(n), 20., 4400))
            f.close()
            im, missing, noise = read_image(ismrmrd, path)
            c, r = find_marker(abs(im))
            out.append(f"{name}: noise readouts {noise}, missing numbers {missing}, difference from the direct image "
                       f"{100 * difference(image(s), im):.4f} %, marker x {-FOV / 2 + D * c:.1f} y {-FOV / 2 + D * r:.1f} mm, file {os.path.getsize(path)} B")
    write_output(__file__, "d_mrd", out)


if __name__ == "__main__":
    main()
