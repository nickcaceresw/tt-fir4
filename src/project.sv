`default_nettype none

module tt_um_nicklaus_fir4 (
    input  logic [7:0] ui_in,
    output logic [7:0] uo_out,
    input  logic [7:0] uio_in,
    output wire  [7:0] uio_out,
    output wire  [7:0] uio_oe,
    input  logic       ena,
    input  logic       clk,
    input  logic       rst_n
);
    logic [7:0] d1, d2, d3;
    logic [9:0] sum;

    // Explicit zero extension prevents overflow in the additions.
    assign sum = {2'b0, ui_in} + {2'b0, d1}
               + {2'b0, d2}    + {2'b0, d3};

    // uio[0] is sample enable. All bidirectional pins are inputs.
    assign uio_out = 8'b0;
    assign uio_oe  = 8'b0;
    wire unused = &{uio_in[7:1], sum[1:0], 1'b0};

    always_ff @(posedge clk) begin
        if (!rst_n) begin
            d1     <= 8'b0;
            d2     <= 8'b0;
            d3     <= 8'b0;
            uo_out <= 8'b0;
        end else if (ena && uio_in[0]) begin
            d3     <= d2;
            d2     <= d1;
            d1     <= ui_in;
            uo_out <= sum[9:2];
        end
    end
endmodule

`default_nettype wire
