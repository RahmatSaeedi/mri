// Chapter 39: slope limiter of one gradient axis.
// 32767 means 10 mT/m. 30 T/m/s is 0.7864 units in 8 ns, in 1/65536 units: 51538.
// [start: ramp]
module ramp (
    input  wire               clk,
    input  wire signed [15:0] target,
    output wire signed [15:0] value);

    localparam signed [32:0] STEP = 33'sd51538;

    reg  signed [31:0] pos;                  // 16 bits of fraction
    wire signed [31:0] goal = {target, 16'd0};
    wire signed [32:0] gap  = goal - pos;

    always @(posedge clk)
        if      (gap >  STEP) pos <= pos + STEP;
        else if (gap < -STEP) pos <= pos - STEP;
        else                  pos <= goal;

    assign value = pos[31:16];
endmodule
// [end: ramp]
