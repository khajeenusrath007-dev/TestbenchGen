def generate_testbench(module_name, inputs, outputs):
    lines = []
    lines.append(f"module {module_name}_tb;")
    lines.append("")

    for sig in inputs:
        lines.append(f"reg {sig};")
    for sig in outputs:
        lines.append(f"wire {sig};")
    lines.append("")
    lines.append(f"{module_name} uut (")
    all_ports = inputs + outputs
    for i, sig in enumerate(all_ports):
        comma = "," if i < len(all_ports) - 1 else ""
        lines.append(f"    .{sig}({sig}){comma}")
    lines.append(");")
    lines.append("")
    lines.append("initial begin")
    lines.append(f'    $dumpfile("{module_name}.vcd");')
    lines.append(f"    $dumpvars(0, {module_name}_tb);")
    lines.append("")

    for sig in inputs:
        lines.append(f"    {sig} = 0;")
    lines.append("    #10;")
    lines.append("")
    lines.append("    // Add your test cases here")
    lines.append("    // Example: signal_name = value; #10;")
    lines.append("")
    lines.append("    $finish;")
    lines.append("end")
    lines.append("")
    lines.append("endmodule")

    return "\n".join(lines)

if __name__ == "__main__":
    print("Verilog Testbench Auto-Generator\n" + "="*40 + "\n")

    print("Example 1: 4x2 Encoder")
    tb = generate_testbench("enc4x2", ["in"], ["out"])
    print(tb)
    print()

    print("Example 2: 8x1 MUX")
    tb2 = generate_testbench("mux8x1", ["in", "sel"], ["out"])
    print(tb2)
    print()

    print("Example 3: 4-bit SISO Shift Register")
    tb3 = generate_testbench("siso4bit", ["clk", "reset", "serial_in"], ["q"])
    print(tb3)
