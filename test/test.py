import random
from collections import deque

import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def fir_test(dut):
    history = deque([0] * 4, maxlen=4)
    expected = 0

    async def cycle(x=0, valid=1, ena=1, reset=0):
        nonlocal expected
        dut.clk.value = 0
        dut.rst_n.value = 0 if reset else 1
        dut.ena.value = ena
        dut.ui_in.value = x
        dut.uio_in.value = valid
        await Timer(500, "ns")

        dut.clk.value = 1
        if reset:
            history.clear()
            history.extend([0] * 4)
            expected = 0
        elif valid and ena:
            history.appendleft(x)
            expected = sum(history) // 4

        await Timer(500, "ns")
        actual = int(dut.uo_out.value)
        assert actual == expected, (
            f"x={x}, valid={valid}, ena={ena}, reset={reset}: "
            f"expected {expected}, received {actual}"
        )
        assert int(dut.uio_oe.value) == 0
        assert int(dut.uio_out.value) == 0
        return actual

    await cycle(reset=1)

    # Impulse response, exact expected values.
    assert [await cycle(v) for v in [252, 0, 0, 0, 0]] == [63, 63, 63, 63, 0]

    await cycle(reset=1)
    assert [await cycle(200) for _ in range(5)] == [50, 100, 150, 200, 200]

    await cycle(reset=1)
    assert [await cycle(255) for _ in range(5)] == [63, 127, 191, 255, 255]
    assert await cycle(0, valid=0) == 255
    assert await cycle(0, ena=0) == 255
    assert await cycle(0) == 191

    # Reset has priority even when disabled.
    assert await cycle(255, valid=0, ena=0, reset=1) == 0
    assert await cycle(3) == 0  # truncation

    rng = random.Random(42)
    for _ in range(1000):
        await cycle(rng.randrange(256), rng.randrange(2),
                    rng.randrange(2), int(rng.randrange(40) == 0))
