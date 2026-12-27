"""Chapter 43: send a file of the test object to a small archive ON THIS COMPUTER and ask for it back.

    pip install pynetdicom              # in an environment of its own
    python companion/ch43/send.py

The archive listens only on 127.0.0.1, for a second. Do not point this program at a hospital's computer.
"""
import io
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive import MARKER, check, first_pixel, image, readouts, save  # noqa: E402
from bookdata import write_output  # noqa: E402


def main():
    try:
        from pynetdicom import AE, evt
        from pynetdicom.sop_class import MRImageStorage, Verification
    except ImportError:
        sys.exit("package pynetdicom is not installed: see the first lines of this file")
    from pydicom.uid import ExplicitVRLittleEndian
    got = {}

    def store(event):
        d = event.dataset
        d.file_meta = event.file_meta
        got[d.SOPInstanceUID] = d
        return 0x0000

    server = AE(ae_title="SMALL_ARCHIVE")
    server.add_supported_context(MRImageStorage, ExplicitVRLittleEndian)
    server.add_supported_context(Verification)
    running = server.start_server(("127.0.0.1", 0), block=False, evt_handlers=[(evt.EVT_C_STORE, store)])
    first, direction = first_pixel("HFS", 20.)
    d = save(io.BytesIO(), abs(image(readouts())), first, direction, (2., 2.), "HFS")
    client = AE(ae_title="TEST_CLIENT")
    client.add_requested_context(MRImageStorage, ExplicitVRLittleEndian)
    client.add_requested_context(Verification)
    link = client.associate("127.0.0.1", running.server_address[1], ae_title="SMALL_ARCHIVE")
    out = [f"connection accepted: {link.is_established}", f"C-ECHO status {link.send_c_echo().Status:#06x}", f"C-STORE status {link.send_c_store(d).Status:#06x}"]
    link.release()
    running.shutdown()
    back = got[d.SOPInstanceUID]
    buf = io.BytesIO()
    back.save_as(buf, enforce_file_format=True)
    buf.seek(0)
    seen, ok = check(buf, np.array(MARKER))
    out.append(f"pixels unchanged: {back.PixelData == d.PixelData}; marker {np.round(seen, 1)} {'pass' if ok else 'FAIL'}")
    write_output(__file__, "k_send", out)


if __name__ == "__main__":
    main()
