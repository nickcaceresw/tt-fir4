# Tiny Tapeout FIR starter overlay

This archive is an overlay, not the full upstream template.
Create a repository from https://github.com/TinyTapeout/ttsky-verilog-template
(or the official template for your chosen shuttle). Clone it. From the
root of that clone, unzip this archive, then update the existing Makefile:
    
    sed -i -E 's/^(PROJECT_SOURCES[[:space:]]*=[[:space:]]*)project\.v/\1project.sv/' test/Makefile
    grep '^PROJECT_SOURCES' test/Makefile

Check the result is PROJECT_SOURCES = project.sv. Leave all other Makefile
lines and the supplied GitHub workflows untouched. The old example project.v
is not listed in the source files; remove it if desired.

In src/config.json, set CLOCK_PERIOD to 1000 (nanoseconds, 1 MHz), leaving
the other settings intact. Confirm the template's info.yaml schema and
workflow tag match the chosen shuttle. Check the top module name is unique.

On Ubuntu:

    sudo apt install iverilog make python3-venv
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r test/requirements.txt
    cd test
    make -B

Enable GitHub Actions and GitHub Pages (source GitHub Actions) as required
by the template. Commit and push. Check RTL, GDS, gate-level tests, docs and
prechecks. Inspect timing reports and the physical layout. Submit ONLY
a passing revision through https://app.tinytapeout.com/ on the correct
shuttle, after confirming pricing and terms.

This overlay has been reviewed but has not been run through an HDL
simulator or ASIC hardening flow in the authoring environment.
