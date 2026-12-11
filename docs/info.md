## How it works

A four-tap moving-average FIR. On each rising clock edge with ena and
SAMPLE_EN high, the filter accepts an unsigned byte and outputs
floor((x[n]+x[n-1]+x[n-2]+x[n-3])/4). It remembers the three previous
accepted samples. The sum is 10 bits wide; the result is bits 9:2.
If either enable is low, the output and history hold. Active-low
synchronous reset clears all history and the output.

## How to test

Select the project and assert rst_n low for at least one rising clock
edge, then assert rst_n high. Drive SAMPLE_EN (uio[0]) high and supply
one unsigned byte on ui_in per clock. An impulse sequence 252,0,0,0,0
must produce 63,63,63,63,0 on uo_out after the corresponding edges.
Reset again, then send repeated 200 to obtain 50,100,150,200,200.
All bidirectional pins are inputs; only uio[0] is used.

## External hardware

A Tiny Tapeout-compatible demo board and a digital source/sink, such
as the demo board controller, an FPGA, or a logic analyzer. No analog
components are required.
