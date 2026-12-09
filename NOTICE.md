# Notices

## This repository

Scripts, patches and documentation in this repository were written for this project and are
licensed under the **GNU General Public License, version 2** (GPL-2.0-only), see [LICENSE](LICENSE).
Kernel patches are GPL-2.0 like the code they modify. Contributions are accepted under the same
licence.

## Release images

The SD image and the eMMC flash kit are binary distributions containing third-party software,
each under its own licence, among others:

- **Linux kernel 5.10** (NVIDIA Jetson Linux R35 sources plus this project's patches): GPL-2.0.
- **Ubuntu 26.04 and Ubuntu 18.04 packages:** the licences of the individual packages, see
  `/usr/share/doc/*/copyright` on the running system.
- **NVIDIA Jetson Linux (L4T) R32 components** — bootloader, firmware, GPU and multimedia
  libraries, flashing tools: NVIDIA Software License Agreement for Jetson Linux, see
  `/usr/share/doc/nvidia-l4t-*/copyright` on the 18.04 stage and NVIDIA's Jetson Linux
  licence terms.

NVIDIA, Jetson and CUDA are trademarks of NVIDIA Corporation. Ubuntu is a trademark of
Canonical Ltd. Auvidea is a trademark of Auvidea GmbH. This project is independent and not
affiliated with or endorsed by any of them.

## jetson-nano-ubuntu-26 (igsova)

The Linux 5.10 kernel in the release images is built with the Jetson Nano port patches of
[jetson-nano-ubuntu-26](https://github.com/igsova/jetson-nano-ubuntu-26), and the device-tree
patch in `patches/dts/` applies to its device-tree source. That project is licensed as follows:

```
MIT License

Copyright (c) 2026 igsova

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

-------------------------------------------------------------------------------

Exception: everything under patches/ is licensed under the GNU General Public
License, version 2 only (GPL-2.0-only), the licence of the Linux kernel those
patches and device trees modify. See patches/LICENSE.
```
