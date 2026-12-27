// [start: swap]
module swap (input wire clk, output reg [3:0] a, output reg [3:0] b);
    always @(posedge clk) begin
        a <= b;
        b <= a;
    end
endmodule
// [end: swap]
