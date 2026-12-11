# Jetson Nano 4GB · Ubuntu 26.04

**Long live the Nanos.**

Ubuntu 26.04 LTS with an XFCE desktop for the original NVIDIA Jetson Nano 4GB,
giving a much-loved board a fresh, long-term-supported desktop.

## Why this exists

While tidying up, I came across a couple of Jetson Nanos and wanted to put them to work in my
home lab. It turned out there was no current Ubuntu for them. Now there is.

I really like these boards. And the best part: you can take the Nano module out and put it on
another board with an NVMe slot, such as the Auvidea JN30D. With an SSD it feels like a
different machine. (Running the system from NVMe is not part of this release yet.)

## Builds

Four builds are available:

| Build | Board | Medium |
|---|---|---|
| `sd26-oobe-1.1` | Jetson Nano Developer Kit (P3449, revisions A02 and B01) with the 4GB SD module P3448-0000 | microSD card |
| `sd26-network-1.1` | The same Developer Kits, ready for headless use over the network (no setup wizard) | microSD card |
| `emmc26-oobe-1.1` | Jetson Nano 4GB production module P3448-0002 (eMMC) on an Auvidea JN30D carrier | on-module eMMC |
| `emmc26-network-1.1` | The same module and carrier, ready for headless use over the network | on-module eMMC |

### Network edition (headless SD)

The [network edition](../../releases/tag/v1.1-network) needs no keyboard or monitor: write the SD
card (`sd26-network-1.1`) or flash the eMMC kit (`emmc26-network-1.1`, same steps as
[docs/flash-emmc.md](docs/flash-emmc.md) with the network kit's file names), connect Ethernet and
power, find the board's address in your router and log in with `ssh nvidia@<address>`. The SD build
grows to the whole card by itself after the first start, and every card or flash gets its own SSH
host keys.

**Default login: `nvidia` / `nvidia`.** Change the password with `passwd` right after the first
login, and do not expose SSH to the internet before that.

> **Status:** community project, tested on a small number of boards (see [Testing](docs/testing.md)).
> Use it at your own risk. Nothing here writes to the module's QSPI boot flash or eFuses.

## What you get

- Ubuntu 26.04.1 LTS (Resolute Raccoon), XFCE 4.20, LightDM, Firefox
- A first-boot setup wizard in XFCE: you create your own user; on SD you choose whether to grow the system to the whole card
- GPU and CUDA working, checked automatically at every start; `jtop` included
- Works **with or without a monitor**: plug HDMI in at any time and the screen comes on
- **Safe start:** if Ubuntu 26.04 fails to start, the board falls back to a diagnostic Ubuntu 18.04
  console that shows the reason instead of hanging; after a normal power cut it simply returns to
  26.04 on its own ([how it works](#how-it-works))
- SD build only: an optional, experimental CPU overclock profile (up to 2.0 GHz), off by default

## Download

Release files are on the [GitHub release page](../../releases), with a `SHA256SUMS` file.

| Download | Size | Contains |
|---|---|---|
| `jetson-nano-sd26-oobe-1.1.img.xz` | 1.3 GB | SD card image (14.5 GB unpacked) |
| `emmc26-oobe-1.1-flash-kit.tar.zst.part-00`, `part-01` | 2.7 GB | eMMC flash kit, in two parts (GitHub limits files to 2 GB) |

| File | SHA256 |
|---|---|
| `jetson-nano-sd26-oobe-1.1.img.xz` | `1358f40b4088449756d550276de9fdc37eb84920e5fed4b08606e93abf74e6a4` |
| `jetson-nano-sd26-oobe-1.1.img` (unpacked) | `633508daedd72869616ecc10ae097aab3b721c98f933f680015f956696702d85` |
| `emmc26-oobe-1.1-flash-kit.tar.zst` (joined) | `e1f978df514359d6edb6643daf4a5900a075a7dcbf43f79439aa7185322b2ffd` |

## Install

- **SD card:** write the image to a card of 16 GB or more (32 GB+ recommended; choose Expand in
  the setup wizard to use the whole card) → [docs/flash-sd.md](docs/flash-sd.md)
- **eMMC:** flash from an x86_64 Linux PC over USB in Force Recovery mode → [docs/flash-emmc.md](docs/flash-emmc.md)

Then connect Ethernet (optional) and a monitor (optional), and power on. The first start takes a
few minutes. If no monitor is connected, the board still boots; plug one in whenever you like and
the setup wizard appears.

## How it works

The Nano's bootloader cannot start a modern kernel directly without rewriting its boot flash.
Instead, every start goes through the original Ubuntu 18.04 (L4T R32) stage, which builds a device
tree for this exact board and hands over to a Linux 5.10 kernel with `kexec`. Ubuntu 26.04 runs from
an image file on the same storage.

The 18.04 stage is also the safety net. It checks the 26.04 package and file system before every
start and retries a failed start by itself. After three failed starts in a row it stays in the
18.04 text console with the reason on screen; `sudo jetson-os 26 --reboot` tries 26.04 again.
Details: [docs/how-it-works.md](docs/how-it-works.md), including
[the fallback](docs/how-it-works.md#fallback-to-the-diagnostic-system).

## Documentation

- [Release notes](docs/release-notes.md)
- [Testing and results](docs/testing.md)
- [Known issues](docs/known-issues.md)
- [How it works](docs/how-it-works.md)
- [Patches and scripts in this repository](docs/sources.md)

## Acknowledgements

- This project builds on [igsova](https://github.com/igsova)'s
  [jetson-nano-ubuntu-26](https://github.com/igsova/jetson-nano-ubuntu-26) (MIT), which ported
  NVIDIA's JetPack 5 Linux 5.10 kernel to the Jetson Nano; our kernel is based on its patches.
- [OE4T linux-tegra-5.10](https://github.com/OE4T/linux-tegra-5.10): NVIDIA's Jetson Linux 5.10
  kernel sources, which those patches apply to.
- [Qengineering](https://github.com/Qengineering), for their Jetson Nano overclocking work in
  [Jover](https://github.com/Qengineering/Jover) (GPL-2.0): the additional CPU frequency points of
  the optional SD overclock profile follow it.

## Contributing

Bug reports, test results from other boards and pull requests are welcome, see
[CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

This repository's scripts, patches and documentation are licensed under the
[GNU General Public License v2.0](LICENSE). Improvements to them stay open for everyone.
The release images contain software under many licences, including the Linux kernel (GPL-2.0),
Ubuntu packages, and NVIDIA Jetson Linux (L4T) components under the NVIDIA Software License.
See [NOTICE.md](NOTICE.md).

## Trademarks

Jetson and NVIDIA are trademarks of NVIDIA Corporation. Ubuntu is a trademark of Canonical Ltd.
This project is not affiliated with or endorsed by NVIDIA, Canonical or Auvidea.
