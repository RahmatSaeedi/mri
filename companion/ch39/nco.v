// Chapter 39: oscillator from an accumulator, 16-entry table (chapter 36 has the theory).
// [start: nco]
module nco (
    input  wire        clk,
    input  wire [31:0] word,            // turns per tick, times 2^32
    input  wire [31:0] offset,          // added phase; never written into `phase`
    output reg  [31:0] phase,
    output reg  [7:0]  cosine);

    reg  [7:0]  table_cos [0:15];
    wire [31:0] angle = phase + offset;

    always @(posedge clk) begin
        phase  <= phase + word;         // no start, no reset by the sequencer
        cosine <= table_cos[angle[31:28]];
    end
endmodule
// [end: nco]
