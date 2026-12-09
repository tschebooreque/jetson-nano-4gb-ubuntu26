# Testing

All tests were run on real hardware. "Wizard" means the XFCE first-boot setup reached its ready
state with the GPU/CUDA health check passed, as reported on the serial console.

## Release 1.1

| Check | eMMC on JN30D, P3448-0002 rev. M.0 | SD on Developer Kit B01 |
|---|---|---|
| First start without a monitor → wizard | ✓ | — |
| First start with a 4K monitor → wizard | — | ✓ |
| 3840×2160 at 60 Hz | ✓ chosen automatically | ✓ (see known issues) |
| Wizard completed, XFCE session | ✓ | ✓, system grown to the whole 64 GB card |
| Power cut, start with HDMI unplugged → 26.04, then HDMI → picture | ✓ | ✓ |

4K stress check on the eMMC board: full-screen OpenGL at 3840×2160 together with a memory
bandwidth and CPU load for 90 s: steady 60 fps, zero display underflows, at most 48 °C.

## Release 1.0

| Check | eMMC (JN30D, rev. M.0) | SD (B01) |
|---|---|---|
| First start without a monitor → wizard | ✓ | — |
| HDMI plugged in after 10+ min (screen asleep) → wizard appears | ✓ | — |
| First start with a monitor → wizard | ✓ | ✓ |
| Wizard completed, XFCE | ✓ | ✓ |
| Power cut → 26.04 | ✓ | ✓ |

Long stress run (stress-ng + glmark2, same kernel sources): Developer Kit A02 with the overclock
profile 9 h 54 min, B01 at stock clocks 9 h 49 min, both at most 58 °C, no failures.
