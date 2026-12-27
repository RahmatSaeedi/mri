// Chapter 39: the counter that is first done by hand.
// [start: counter]
module counter3 (
    input  wire       clk,
    output reg  [2:0] n,
    output reg        lamp);

    wire hit = (n == 3'd5);        // wires: always true to n, at once

    always @(posedge clk) begin    // registers: all change together at the tick
        n    <= hit ? 3'd0 : n + 3'd1;
        lamp <= hit;
    end
endmodule
// [end: counter]

// The same with the safer comparison.
module counter3_safe (
    input  wire       clk,
    output reg  [2:0] n,
    output reg        lamp);

    wire hit = (n >= 3'd5);

    always @(posedge clk) begin
        n    <= hit ? 3'd0 : n + 3'd1;
        lamp <= hit;
    end
endmodule
