// Chapter 39: the sequencer. One row of the table = 128 bits:
//   [127:96] wait in ticks since the event before
//   [95:64]  pulse I, Q   [63:16] gradient x, y, z
//   [15] end of the table, [2] receiver on, [1] protection diodes on, [0] amplifier gain on
// Teaching circuit. Not for people, not for a hospital machine: it does not protect anybody.
module sequencer (
    input  wire         clk,
    input  wire         start,          // one tick, already synchronous
    input  wire         stop,           // software or stop chain, already synchronous
    input  wire         clear,          // forget the table; only while run is 0
    input  wire         write,          // one more row
    input  wire [127:0] row,
    output reg          run = 1'b0,
    output reg  [95:0]  out = 96'h2,  // safe from the first moment
    output reg          empty,          // fault: the next row was not there
    output reg          late);          // fault: a wait of 0 inside the table

    // [start: declare]
    localparam SAFE = 96'h2;            // pulse 0, gradients 0, diodes on, gain off

    reg [127:0] mem [0:8191];           // the table
    reg [127:0] q;                      // the row that is due next
    reg [13:0]  addr;                   // its address, one bit more than needed
    reg [31:0]  age;                    // ticks since the event before
    reg [13:0]  have, ready;            // rows written; the same, one tick later
    // [end: declare]

    // [start: decide]
    wire go      = start && !run;
    wire missing = run && (addr >= ready);
    wire fire    = run && !missing && (age >= q[127:96]);
    wire [13:0] next = go ? 14'd0 : fire ? addr + 14'd1 : addr;
    // [end: decide]

    // [start: memory]
    always @(posedge clk) begin
        if (write && !have[13]) mem[have[12:0]] <= row;
        q     <= mem[next[12:0]];
        addr  <= next;
        ready <= clear ? 14'd0 : have;
        have  <= clear ? 14'd0 : (write && !have[13]) ? have + 14'd1 : have;
    end
    // [end: memory]

    // [start: act]
    always @(posedge clk) begin
        age <= (go || !run) ? 32'd0 : fire ? 32'd1 : age + 32'd1;

        if (stop || missing || (fire && q[15])) begin
            run <= 1'b0;                // three ways to the same state
            out <= SAFE;
        end else begin
            if (go)   run <= 1'b1;
            if (fire) out <= q[95:0];
        end

        if (go) begin                   // faults stay until the next start
            empty <= 1'b0;
            late  <= 1'b0;
        end else begin
            if (missing)                    empty <= 1'b1;
            if (fire && (age > q[127:96]))  late  <= 1'b1;
        end
    end
    // [end: act]
endmodule
