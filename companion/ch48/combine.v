// Chapter 48: weighted sum over the receivers for one pixel, one receiver per clock tick.
// No reset: a pixel broken off before `last` spoils the sum of the next one.
// a: number of one receiver, w: its weight; 32767 stands for almost 1. No rounding before the end.
module combine (
    input  wire               clk,
    input  wire               valid,
    input  wire               last,          // the last receiver of this pixel
    input  wire signed [15:0] a_re,
    input  wire signed [15:0] a_im,
    input  wire signed [15:0] w_re,
    input  wire signed [15:0] w_im,
    output reg                done,
    output reg  signed [15:0] re,
    output reg  signed [15:0] im);

    reg  signed [31:0] rr, ii, ri, ir;                // four products, 32 bits each
    reg                valid1, last1;
    reg                first = 1'b1;
    reg  signed [37:0] sum_re, sum_im;                // 32 receivers need 6 bits more

    wire signed [37:0] from_re = first ? 38'sd0 : sum_re;
    wire signed [37:0] from_im = first ? 38'sd0 : sum_im;
    wire signed [37:0] next_re = from_re + rr - ii;
    wire signed [37:0] next_im = from_im + ri + ir;
    wire signed [37:0] near_re = next_re + 38'sd16384;  // half a step: rounds
    wire signed [37:0] near_im = next_im + 38'sd16384;
    wire fits_re = (near_re[37:30] == 8'd0) || (near_re[37:30] == 8'd255);
    wire fits_im = (near_im[37:30] == 8'd0) || (near_im[37:30] == 8'd255);

    // [start: combine]
    always @(posedge clk) begin
        rr <= w_re * a_re;   ii <= w_im * a_im;       // tick 1: multiply
        ri <= w_re * a_im;   ir <= w_im * a_re;
        valid1 <= valid;     last1 <= last;   done <= valid1 && last1;
        if (valid1) begin                             // tick 2: add
            sum_re <= next_re;   sum_im <= next_im;
            first  <= last1;
            if (last1) begin                          // does it fit?
                re <= fits_re ? near_re[30:15] : near_re[37] ? 16'h8000 : 16'h7fff;
                im <= fits_im ? near_im[30:15] : near_im[37] ? 16'h8000 : 16'h7fff;
            end
        end
    end
    // [end: combine]
endmodule
