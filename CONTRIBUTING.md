# Contributing

Thank you for helping to keep the Jetson Nano alive.

## Reporting a problem

Open an issue and include:

- **Board:** Developer Kit revision (A02 or B01) or the carrier board name; module part number
  (P3448-0000 SD or P3448-0002 eMMC) and, if you know it, its hardware revision
- **Build and version:** SD or eMMC, and the release (for example `sd26-oobe-1.1`)
- **What you did and what happened**, step by step; whether a monitor was connected at power-on
- **Logs**, if the board starts:
  - `sudo jetson-os status`
  - `journalctl -b --no-pager > journal.txt`
  - for display problems: `xrandr --verbose` and `sudo dmesg | grep -i tegradc`
- **Serial console output**, if the board does not reach the desktop (UART on the carrier's debug
  header, 115200 baud)

Please remove anything private (network addresses, user names) from logs before posting.

## Test reports

Reports from boards and carriers we have not tested, including "it works", are very welcome.
Add them to an issue with the board details above.

## Pull requests

Pull requests are welcome. Keep changes focused, describe how you tested them on real
hardware, and write code comments and documentation in English.

By contributing you agree that your contribution is licensed under the
[GNU General Public License v2.0](LICENSE), like the rest of this repository.
