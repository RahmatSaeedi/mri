// Chapter 39: reading a table from a memory. Eight rows, waits up to 15 ticks.

// First attempt: the address register is changed at the event,
// so the memory still delivers the old row one tick later.
module player_stale (
    input  wire       clk,
    input  wire       start,
    output reg  [2:0] addr,
    output reg  [3:0] age,
    output reg  [3:0] q,
    output reg        fire);

    reg [3:0] mem [0:7];
    wire due = (age == q);

    always @(posedge clk) begin
        q    <= mem[addr];
        fire <= due && !start;
        if (start) begin
            addr <= 3'd0;
            age  <= 4'd0;
        end else if (due) begin
            addr <= addr + 3'd1;
            age  <= 4'd1;
        end else
            age  <= age + 4'd1;
    end
endmodule

// The memory gets the NEXT address: at the tick of the event the new row is there.
module player (
    input  wire       clk,
    input  wire       start,
    output reg  [2:0] addr,
    output reg  [3:0] age,
    output reg  [3:0] q,
    output reg        fire);

    reg [3:0] mem [0:7];
    // [start: next]
    wire       due  = (age >= q);
    wire [2:0] next = start ? 3'd0 : due ? addr + 3'd1 : addr;

    always @(posedge clk) begin
        q    <= mem[next];         // the row of the next tick
        addr <= next;
        age  <= start ? 4'd0 : due ? 4'd1 : age + 4'd1;
        fire <= due && !start;
    end
    // [end: next]
endmodule
