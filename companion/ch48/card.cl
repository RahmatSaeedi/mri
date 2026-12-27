// Chapter 48: the reconstruction on a graphics processor (OpenCL).
// Many equal work items; each finds from its number which numbers it has to treat.
float2 times(float2 a, float2 b) { return (float2)(a.x * b.x - a.y * b.y, a.x * b.y + a.y * b.x); }

// [start: combine]
kernel void combine(global const float2 *folded, global const float2 *w,
                    global float2 *image, const int coils, const int n)
{
    int x = get_global_id(0), y = get_global_id(1);     // number of this pixel
    int from = (y % n) * 128 + x, to = y * 128 + x;
    float2 sum = (float2)(0, 0);
    for (int c = 0; c < coils; c++)
        sum += times(w[c * 128 * 128 + to], folded[c * n * 128 + from]);
    image[to] = sum;
}
// [end: combine]

// One group = one transform of length n (a power of two), in the fast memory of the group.
// Group (i, j, k) reads in[off + i*A + j*B + k*D + m*step] and writes `keep` numbers from number `low` on.
kernel void transform(global const float2 *in, global float2 *out, local float2 *x, local float2 *y, const int n,
                      const int step, const int A, const int B, const int low, const int keep,
                      const int ostep, const int OA, const int OB, const int sign_in, const int D, const int OD)
{
    int me = get_local_id(0), h = n / 2;
    int i = get_group_id(0), j = get_group_id(1), k = get_group_id(2);
    int base = i * A + j * B + k * D, obase = i * OA + j * OB + k * OD;
    float s = (sign_in && (me & 1)) ? -1.0f : 1.0f;     // h is even, so me and me + h have the same sign
    x[me] = in[base + me * step] * s;
    x[me + h] = in[base + (me + h) * step] * s;
    barrier(CLK_LOCAL_MEM_FENCE);
    for (int m = 1; m < n; m *= 2) {
        int q = me & (m - 1), to = ((me - q) << 1) + q;
        float a = M_PI_F * q / m;
        float2 u = x[me], v = times(x[me + h], (float2)(cos(a), sin(a)));
        y[to] = u + v;
        y[to + m] = u - v;
        barrier(CLK_LOCAL_MEM_FENCE);
        local float2 *t = x; x = y; y = t;
    }
    for (int p = me; p < n; p += h) {
        int o = p - low;
        if (o >= 0 && o < keep) out[obase + o * ostep] = x[p] / n;
    }
}
