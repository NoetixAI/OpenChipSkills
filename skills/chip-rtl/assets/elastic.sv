`timescale 1ns/1ps
module elastic #(parameter int W = 8) (
    input logic clk, rst_n, in_valid, out_ready,
    input logic [W-1:0] in_data,
    output logic in_ready, out_valid,
    output logic [W-1:0] out_data
);
    assign in_ready = !out_valid || out_ready;

    always_ff @(posedge clk) begin
        if (!rst_n) out_valid <= 1'b0;
        else if (in_ready) begin
            out_valid <= in_valid;
            if (in_valid) out_data <= in_data;
        end
    end
endmodule
