// Chapter 39: the start circuit of the opening. It passes every simulation. Do not use it.
module first_start (input wire clk, input wire pin, output wire start);
    // [start: first]
    reg s1, s3;

    always @(posedge clk) begin
        s1 <= pin;
        s3 <= s1;                       // the value before, to see the edge
    end
    assign start = s1 && !s3;           // goes straight to the sequencer
    // [end: first]
endmodule
