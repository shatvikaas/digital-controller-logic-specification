
`timescale 1ns/1ps

module digital_controller_tb;

    reg reset;
    reg enable;
    reg input_a;
    reg input_b;

    wire output_y;

    // Instantiate the Digital Controller
    digital_controller dut (
        .reset(reset),
        .enable(enable),
        .input_a(input_a),
        .input_b(input_b),
        .output_y(output_y)
    );

    initial begin

        $dumpfile("digital_controller.vcd");
        $dumpvars(0, digital_controller_tb);

        $display("R E A B | Y");
        $display("-------------");

        // Apply all 16 input combinations
        for (integer i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = i;
            #10;

            $display("%b %b %b %b | %b",
                     reset, enable, input_a, input_b, output_y);
        end

        $display("Simulation completed.");
        $finish;

    end

endmodule
