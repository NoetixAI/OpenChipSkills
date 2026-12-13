`timescale 1ns/1ps
module tb;
    logic clk = 0, rst_n, in_valid, out_ready, in_ready, out_valid;
    logic [7:0] in_data, out_data;
    elastic dut (.*);
    always #5 clk = ~clk;

    task automatic tick(input logic reset_n, v, r, input logic [7:0] data,
                        input logic accepted, full, input logic [7:0] expected);
        rst_n = reset_n;
        in_valid = v;
        out_ready = r;
        in_data = data;
        @(posedge clk);
        if ((rst_n && in_valid && in_ready) !== accepted)
            $fatal(1, "handshake mismatch t=%0t", $time);
        @(negedge clk);
        if (out_valid !== full || (full && out_data !== expected))
            $fatal(1, "slot mismatch t=%0t", $time);
    endtask
    initial begin
        // reset, fill, stall twice, replace twice, drain, refill, flush, idle
        tick(0,0,0, 0,0,0, 0);
        tick(1,1,0,11,1,1,11);
        tick(1,1,0,22,0,1,11);
        tick(1,1,0,22,0,1,11);
        tick(1,1,1,22,1,1,22);
        tick(1,1,1,33,1,1,33);
        tick(1,0,1, 0,0,0, 0);
        tick(1,1,1,44,1,1,44);
        tick(0,1,0,55,0,0, 0);
        tick(1,0,1, 0,0,0, 0);
        $display("PASS: 10 cycles");
        $finish;
    end
endmodule
