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

Two builds are available:

| Build | Board | Medium |
|---|---|---|
| `sd26-oobe-1.1` | Jetson Nano Developer Kit (P3449, revisions A02 and B01) with the 4GB SD module P3448-0000 | microSD card |
| `emmc26-oobe-1.1` | Jetson Nano 4GB production module P3448-0002 (eMMC) on an Auvidea JN30D carrier | on-module eMMC |

> **Status:** community project, tested on a small number of boards (see [Testing](docs/testing.md)).
> Use it at your own risk. Nothing here writes to the module's QSPI boot flash or eFuses.

## What you get

- Ubuntu 26.04.1 LTS (Resolute Raccoon), XFCE 4.20, LightDM, Firefox
- A first-boot setup wizard in XFCE: you create your own user; on SD you choose whether to grow the system to the whole card
- GPU and CUDA working, checked automatically at every start; `jtop` included
- Works **with or without a monitor**: plug HDMI in at any time and the screen comes on
- **4K monitors**: 3840×2160 at 60 Hz (new in 1.1)
- Automatic return to Ubuntu 26.04 after a power cut; after three failed starts the board
  stays in a diagnostic Ubuntu 18.04 text console that tells you why
- SD build only: an optional, experimental CPU overclock profile (up to 2.0 GHz), off by default

## Download

Release files are attached to the [GitHub release](../../releases) as parts under 2 GB.
Join them and check the checksums before use:

```bash
cat jetson-nano-sd26-oobe-1.1.img.xz.part-* > jetson-nano-sd26-oobe-1.1.img.xz
sha256sum -c SHA256SUMS
```

| File | SHA256 (unpacked) |
|---|---|
| `jetson-nano-sd26-oobe-1.1.img` (14.5 GB) | `633508daedd72869616ecc10ae097aab3b721c98f933f680015f956696702d85` |
| `emmc26-oobe-1.1-flash-kit.tar.zst` (2.7 GB) | `e1f978df514359d6edb6643daf4a5900a075a7dcbf43f79439aa7185322b2ffd` |

## Install

- **SD card:** write the image to a card of 16 GB or more → [docs/flash-sd.md](docs/flash-sd.md)
- **eMMC:** flash from an x86_64 Linux PC over USB in Force Recovery mode → [docs/flash-emmc.md](docs/flash-emmc.md)

Then connect Ethernet (optional) and a monitor (optional), and power on. The first start takes a
few minutes. If no monitor is connected, the board still boots; plug one in whenever you like and
the setup wizard appears.

## How it works

The Nano's bootloader cannot start a modern kernel directly without rewriting its boot flash.
Instead, every start goes through the original Ubuntu 18.04 (L4T R32) stage, which builds a device
tree for this exact board and hands over to a Linux 5.10 kernel with `kexec`. Ubuntu 26.04 runs from
an image file on the same storage. Details: [docs/how-it-works.md](docs/how-it-works.md).

## Documentation

- [Release notes](docs/release-notes.md)
- [Testing and results](docs/testing.md)
- [Known issues](docs/known-issues.md)
- [How it works](docs/how-it-works.md)
- [Patches and scripts in this repository](docs/sources.md)

## Contributing

Bug reports, test results from other boards and pull requests are welcome, see
[CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

This repository's scripts, patches and documentation are licensed under the
[GNU General Public License v2.0](LICENSE). Improvements to them stay open for everyone.
The release images contain software under many licences, including the Linux kernel (GPL-2.0),
Ubuntu packages, and NVIDIA Jetson Linux (L4T) components under the NVIDIA Software License.
See [NOTICE.md](NOTICE.md).

## Support

If this brought your Nano back to life, you can
[buy me a coffee](https://buymeacoffee.com/tschebooreque). Thank you!

## Trademarks

Jetson and NVIDIA are trademarks of NVIDIA Corporation. Ubuntu is a trademark of Canonical Ltd.
This project is not affiliated with or endorsed by NVIDIA, Canonical or Auvidea.
