# Verilog Testbench Auto-Generator

## Overview
A Python tool that auto-generates a boilerplate Verilog testbench file from a module's name and port list. Given a module name, a list of input signals, and a list of output signals, it produces a ready-to-use testbench with signal declarations, module instantiation, VCD dump setup, and a placeholder for test cases - eliminating the repetitive boilerplate every new Verilog project needs.

## Why This Is Useful
Every Verilog project in this portfolio starts with the same testbench structure: declare regs/wires, instantiate the module under test, set up $dumpfile/$dumpvars, then write test cases. This tool automates that repetitive first step, letting me focus on writing meaningful test cases instead of retyping boilerplate.

## Known Limitation (Honest Note)
This version treats every signal as a single bit (reg/wire) and does not yet support multi-bit signals like [3:0] in. For multi-bit ports, the generated declaration would need manual editing to add the bit-width. Supporting bit-width specification (e.g. passing input as a tuple like ("in", 4)) is a natural next extension.

## Example Usage
generate_testbench("enc4x2", ["in"], ["out"])
generate_testbench("mux8x1", ["in", "sel"], ["out"])
generate_testbench("siso4bit", ["clk", "reset", "serial_in"], ["q"])

These examples use module names and ports from my actual Verilog projects (Enc4x2, Mux8x1, SISO4bit) in this portfolio.

## Files
- tb_generator.py - main script
- output.txt - full saved output for all 3 examples
- tb_generator_output.png - screenshot of terminal output

## How to Run
python tb_generator.py

## Tools Used
- Python 3.14
