"""Chapter 48: the same prepared program on a graphics processor. Needs pyopencl and a driver; nothing else in
this folder needs it. The numbers in measured.json that begin with card_ come from here."""
from __future__ import annotations

import os
import time

import numpy as np
import pyopencl as cl

from chain import COILS, LINES, PIXELS, SAMPLES, weights

HERE = os.path.dirname(os.path.abspath(__file__))


class Card:
    """images: how many images are treated with one start."""

    def __init__(self, s, r=1, images=1):
        self.r, self.n, self.images = r, LINES // r, images
        self.ctx = cl.create_some_context(interactive=False)
        self.name = self.ctx.devices[0].name
        self.q = cl.CommandQueue(self.ctx, properties=cl.command_queue_properties.PROFILING_ENABLE)
        with open(os.path.join(HERE, "card.cl"), encoding="utf-8") as fh:
            prg = cl.Program(self.ctx, fh.read()).build()
        n, f, i32 = self.n, cl.mem_flags, np.int32
        back = (-1.0) ** (np.arange(n)[:, None] + np.arange(64, 192))
        w = (weights(s.astype(complex), r) * back).astype(np.complex64)      # [r, receiver, y, x]
        w = np.ascontiguousarray(w.transpose(1, 0, 2, 3)).reshape(COILS, LINES, PIXELS)
        size = n * SAMPLES * COILS * 8
        self.shape = (images, n, SAMPLES, COILS)
        self.d_raw = cl.Buffer(self.ctx, f.READ_ONLY, size * images)
        self.d_rows = cl.Buffer(self.ctx, f.READ_WRITE, size * images // 2)
        self.d_fold = cl.Buffer(self.ctx, f.READ_WRITE, size * images // 2)
        self.d_w = cl.Buffer(self.ctx, f.READ_ONLY | f.COPY_HOST_PTR, hostbuf=w)
        self.d_img = cl.Buffer(self.ctx, f.WRITE_ONLY, images * LINES * PIXELS * 8)
        self.pin = cl.Buffer(self.ctx, f.READ_WRITE | f.ALLOC_HOST_PTR, size * images)
        self.host, _ = cl.enqueue_map_buffer(self.q, self.pin, cl.map_flags.WRITE, 0, self.shape, np.complex64)
        self.img = np.empty((images, LINES, PIXELS), np.complex64)
        loc = lambda: cl.LocalMemory(SAMPLES * 8)                             # noqa: E731
        self.k1, self.k2 = cl.Kernel(prg, "transform"), cl.Kernel(prg, "transform")
        self.k3 = [cl.Kernel(prg, "combine") for _ in range(images)]
        self.k1.set_args(self.d_raw, self.d_rows, loc(), loc(), i32(SAMPLES), i32(COILS), i32(SAMPLES * COILS), i32(1),
                         i32(64), i32(PIXELS), i32(1), i32(PIXELS), i32(n * PIXELS), i32(1),
                         i32(n * SAMPLES * COILS), i32(COILS * n * PIXELS))
        self.k2.set_args(self.d_rows, self.d_fold, loc(), loc(), i32(n), i32(PIXELS), i32(1), i32(n * PIXELS),
                         i32(0), i32(n), i32(PIXELS), i32(1), i32(n * PIXELS), i32(1 if r == 1 else 0),
                         i32(COILS * n * PIXELS), i32(COILS * n * PIXELS))
        self.parts = []
        for b, k in enumerate(self.k3):
            a = self.d_fold.get_sub_region(b * size // 2, size // 2) if images > 1 else self.d_fold
            o = self.d_img.get_sub_region(b * LINES * PIXELS * 8, LINES * PIXELS * 8) if images > 1 else self.d_img
            self.parts += [a, o]
            k.set_args(a, self.d_w, o, i32(COILS), i32(n))

    def __call__(self, raw=None, lines=None):
        """Returns the images; self.t holds the times in ms: copy in, start and calculate, copy out, calculate alone."""
        n, b, q = self.n, self.images, self.q
        t0 = time.perf_counter()
        if raw is not None:
            i = slice(None) if lines is None else np.asarray(lines) // self.r
            self.host.reshape(self.shape)[:, i] = raw
        t1 = time.perf_counter()
        cl.enqueue_copy(q, self.d_raw, self.host, is_blocking=True)
        t2 = time.perf_counter()
        ev = [cl.enqueue_nd_range_kernel(q, self.k1, (SAMPLES // 2 * n, COILS, b), (SAMPLES // 2, 1, 1)),
              cl.enqueue_nd_range_kernel(q, self.k2, (n // 2 * PIXELS, COILS, b), (n // 2, 1, 1))]
        ev += [cl.enqueue_nd_range_kernel(q, k, (PIXELS, LINES), None) for k in self.k3]
        q.finish()
        t3 = time.perf_counter()
        cl.enqueue_copy(q, self.img, self.d_img, is_blocking=True)
        t4 = time.perf_counter()
        work = sum(e.profile.end - e.profile.start for e in ev) / 1e6
        self.t = [(t1 - t0) * 1e3, (t2 - t1) * 1e3, (t3 - t2) * 1e3, (t4 - t3) * 1e3, work]
        return self.img[0] if b == 1 else self.img
