// Chapter 39: start from outside, from an instrument whose clock is not ours.
// Not for people. The missing-pulse flag is information, not supervision.
module gate (
    input  wire        clk,
    input  wire        pin,             // the wire from outside
    input  wire        arm,
    input  wire [31:0] delay,           // ticks from the edge to the start, 1 or more
    input  wire [31:0] ignore,          // ticks without a second pulse
    input  wire [31:0] limit,           // no edge for so long: report it
    output reg         start,
    output reg         lost);

    // [start: sync]
    (* ASYNC_REG = "TRUE" *) reg s1, s2;
    reg s3;

    always @(posedge clk) begin
        s1 <= pin;                      // may hesitate; nobody else looks at it
        s2 <= s1;                       // had almost a whole tick to settle
        s3 <= s2;                       // the value before, to see the edge
    end
    wire edge_seen = s2 && !s3;
    // [end: sync]

    // [start: rules]
    reg  [31:0] since;                  // ticks since the last accepted edge
    reg         open;                   // an edge is waiting for its delay
    wire accept = arm && edge_seen && (since >= ignore);

    always @(posedge clk) begin
        since <= accept ? 32'd1 : (since == 32'hFFFFFFFF) ? since : since + 32'd1;
        open  <= accept ? 1'b1 : (start || !arm) ? 1'b0 : open;
        start <= open && arm && !start && !accept && (since >= delay);
        lost  <= arm && (since >= limit);
    end
    // [end: rules]
endmodule
