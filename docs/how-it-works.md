# How it works

The Jetson Nano's boot chain (on-module QSPI flash with NVIDIA's bootloader) belongs to
L4T R32 and only starts its own Linux 4.9 kernel with its own device tree. Replacing it means
rewriting the QSPI flash, which this project deliberately never does.

## The start sequence

1. **Bootloader (unchanged).** cboot starts the original Ubuntu 18.04 / L4T R32.7 system from
   the SD card or eMMC. With a monitor connected it also initialises HDMI.
2. **Bridge (Ubuntu 18.04 stage).** A systemd service checks the integrity of the 26.04 package,
   captures this boot's live device tree, framebuffer and memory-controller tables, and builds a
   device tree for Linux 5.10 from them (`port/…-r35.dts` + the live tree). It then loads a Linux
   5.10.216 kernel with `kexec`.
3. **Ubuntu 26.04.** The 5.10 kernel mounts the 26.04 root file system from an image file on the
   same partition and starts LightDM and XFCE. A health check confirms GPU, CUDA and the desktop
   and marks the start as good.

If a 26.04 start does not reach the healthy state three times in a row, the bridge stays in
Ubuntu 18.04, shows the reason on a text console, and waits: `sudo jetson-os 26 --reboot` tries
again.

## Kernel

Linux 5.10.216 from NVIDIA's Jetson Linux R35 sources, with the Tegra210 support that JetPack 4
still carries (tegradc display driver, nvgpu), built for the Nano. Changes include:

- **speedo-index guard** (`patches/kernel/`): modules with a CPU speedo ID of 6 or higher
  (seen on P3448-0002 revision M.0, ID 9) indexed past a frequency table, so DVFS and the GPU
  failed to start.
- SD build: an optional CPU overclock path (DFLL tables), enabled only with the
  `nano_sd_cpu_oc=1` kernel parameter and `sudo nano-cpu-profile oc`.

## Display

- The HDMI head runs behind the SMMU. Its framebuffer is 40 MiB (`patches/dts/`), enough for
  3840×2160; release 1.0 used 16 MiB and stopped at 2560×1440.
- Without a monitor X still starts. A udev rule on the HDMI hotplug event runs
  `jetson-hdmi-autoon` (`overlay/`), which sets a mode if the output has none and always wakes a
  screen that DPMS has switched off.
