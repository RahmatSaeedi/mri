module sequence_engine #(
    parameter EVT_AW = 12,          // event RAM address width (4096 events)
    parameter EVT_DW = 64           // event word width
)(
    input  wire         clk,        // 100 MHz system clock
    input  wire         rst_n,      // active-low synchronous reset
    input  wire         start,      // one-cycle pulse: begin block
    output reg          busy,       // high while a block is running

    // Event RAM read port (port B of a true-dual-port BRAM;
    // host writes through port A)
    output reg  [EVT_AW-1:0] evt_addr,
    input  wire [EVT_DW-1:0] evt_data,

    // Decoded control outputs to the subsystem drivers
    output reg  [3:0]   ev_opcode,  // event opcode, valid for 1 cycle
    output reg  [3:0]   ev_channel,
    output reg  [23:0]  ev_payload,
    output reg          ev_strobe   // 1-cycle strobe: a new event fired
);

    // --- Global time counter ---------------------------------------
    reg [31:0] time_cnt;

    // --- Prefetched next-event registers ---------------------------
    reg [31:0] next_time;
    reg [3:0]  next_op;
    reg [3:0]  next_ch;
    reg [23:0] next_pl;

    // --- FSM states ------------------------------------------------
    localparam S_IDLE   = 2'd0;
    localparam S_FETCH  = 2'd1;     // wait for BRAM read latency
    localparam S_RUN    = 2'd2;     // counting time, waiting for match
    reg [1:0] state;

    // Sentinel opcode 4'hF marks "end of block"
    localparam OP_END = 4'hF;

    always @(posedge clk) begin
        if (!rst_n) begin
            state     <= S_IDLE;
            busy      <= 1'b0;
            ev_strobe <= 1'b0;
            evt_addr  <= {EVT_AW{1'b0}};
            time_cnt  <= 32'd0;
        end else begin
            ev_strobe <= 1'b0;      // default: no event this cycle

            case (state)
            // -----------------------------------------------------
            S_IDLE: begin
                busy <= 1'b0;
                if (start) begin
                    evt_addr <= {EVT_AW{1'b0}};   // first event
                    time_cnt <= 32'd0;
                    busy     <= 1'b1;
                    state    <= S_FETCH;
                end
            end
            // -----------------------------------------------------
            // BRAM has 1-cycle read latency: evt_data is valid the
            // cycle after evt_addr is presented. We latch it here.
            S_FETCH: begin
                next_time <= evt_data[63:32];
                next_op   <= evt_data[31:28];
                next_ch   <= evt_data[27:24];
                next_pl   <= evt_data[23:0];
                state     <= S_RUN;
            end
            // -----------------------------------------------------
            S_RUN: begin
                time_cnt <= time_cnt + 32'd1;

                // Fire when global time reaches the event timestamp.
                if (time_cnt == next_time) begin
                    if (next_op == OP_END) begin
                        state <= S_IDLE;     // block complete
                    end else begin
                        // Drive decoded outputs for exactly one cycle
                        ev_opcode  <= next_op;
                        ev_channel <= next_ch;
                        ev_payload <= next_pl;
                        ev_strobe  <= 1'b1;
                        // Advance to next event and prefetch it
                        evt_addr   <= evt_addr + 1'b1;
                        state      <= S_FETCH;
                    end
                end
            end
            default: state <= S_IDLE;
            endcase
        end
    end
endmodule
