# Patches and scripts in this repository

| Path | What it is |
|---|---|
| `patches/kernel/0001-tegra210-dvfs-guard-cpu-lp-speedo-id.patch` | Kernel fix for modules with CPU speedo ID ≥ 6 (both builds since 1.0) |
| `patches/dts/0001-hdmi-framebuffer-40MiB.patch` | Device-tree change of release 1.1 (4K) |
| `overlay/` | HDMI hotplug handling installed in Ubuntu 26.04: udev rule, systemd unit, `jetson-hdmi-autoon` |
| `tools/fb4k_patch.py` | The script that turned the verified 1.0 images into 1.1 (mounts outer and inner file systems, edits, re-checks SHA256SUMS) |

The kernel port itself (the Linux 5.10 patches for the Nano and the device-tree source) comes from
[igsova/jetson-nano-ubuntu-26](https://github.com/igsova/jetson-nano-ubuntu-26) (MIT, see
[NOTICE.md](../NOTICE.md)); this project adds the patches listed above.

The complete image build pipeline (Ubuntu 26.04 root file system, the 18.04 bridge, kernel
configuration and the remaining patches) is not published yet. It currently depends on local
artefacts and will be cleaned up and added in a later step.
