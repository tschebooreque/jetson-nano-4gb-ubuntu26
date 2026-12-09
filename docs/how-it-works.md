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

## Fallback to the diagnostic system

Ubuntu 18.04 is never removed: it is the first stage of every start and doubles as a rescue
system. The bridge keeps a small state directory on the 18.04 file system
(`/var/lib/jetson-os-switch`) and decides at every start whether to hand over to 26.04.

**Before every handover** the bridge checks, and stays in 18.04 if any check fails:

- the 26.04 package (kernel, initramfs, device-tree sources) against its `SHA256SUMS`;
- that the 26.04 image file is present, owned by root and has the expected file-system UUID;
- the 26.04 file system with `e2fsck`. After a power cut it repairs what the quick check cannot
  (`e2fsck -fy`);
- that the device tree generated for this boot is consistent with the live hardware
  (framebuffer, memory-controller and video-protection-region values captured on this boot).

**Counting failed starts.** Just before `kexec` the bridge writes a `running` marker. When
Ubuntu 26.04 has started and its health check has confirmed the GPU, CUDA and the desktop, it
records `healthy` for that start.

- A start that reached `healthy` and then lost power is **not** a failure: the markers are cleared
  and 26.04 starts again.
- A start that never reached `healthy` (kernel panic, hang, failed health check, power lost during
  the start) counts as a failure. The bridge retries automatically.
- After **three failed starts in a row** the bridge stops: it stays in Ubuntu 18.04, stops its
  graphical desktop and shows a text console with the reason, for example
  `Ubuntu 26.04 did not start 3 times in a row`. There is no endless reboot loop.
- If preparing the handover itself fails (one of the checks above), the board also stays in the
  18.04 console with the reason.

**Getting back to 26.04.** Log in on the 18.04 console (or over SSH) and run:

```bash
sudo jetson-os status          # what happened: mode, failure count, reason
sudo jetson-os 26 --reboot     # clear the block and try Ubuntu 26.04 again
```

Other modes, from either system:

```bash
sudo jetson-os once24 --reboot   # start 18.04 once, then return to 26.04
sudo jetson-os rescue --reboot   # stay in 18.04 until you select 26 again
```

**What you see.** With a monitor connected, the 18.04 desktop does not start; the screen
switches to the text console (tty1), whose login banner names the reason and the command to
retry. Without a monitor, the board is reachable over SSH and the serial console as usual, and
`sudo jetson-os status` shows the same reason.

**Logs** of the last attempt, on the 18.04 file system in `/var/lib/jetson-os-switch/`:

| File | Contents |
|---|---|
| `integrity.log` | checksum check of the 26.04 package |
| `image-fsck.log` | file-system check and repair of the 26.04 image |
| `dt-validation.log` | device-tree generation for this boot |
| `blocked`, `failures` | why the bridge stopped, and the failed-start count |

The 26.04 journal of a failed start can be read from 18.04 by mounting the image file
(`/var/lib/jetson-os-images/*.img`) read-only.

The SD and eMMC builds use the same logic; only the package path differs
(`/opt/jetson-sd26` or `/opt/jetson-emmc26`).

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
