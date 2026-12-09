# Release notes

## 1.1 — 2026-12-09

- **4K monitors get 3840×2160 at 60 Hz.** The HDMI framebuffer grows from 16 MiB to 40 MiB
  (the kernel default). In 1.0 the framebuffer size check refused every 4K mode and the desktop
  stopped at 2560×1440. The head sits behind the SMMU, so the buffer does not use the CMA area
  the GPU needs.
- Everything else is byte-identical to 1.0 (same kernels, same packages).

## 1.0 — 2026-12-08

- First release: SD `sd26-oobe-1.0` and eMMC `emmc26-oobe-1.0`.
- Starts with or without a monitor; HDMI hotplug turns the screen on, including a screen that
  DPMS switched off while the board ran headless.
- XFCE first-boot setup wizard, centred also when the monitor is connected late.
- Always returns to Ubuntu 26.04 after a power cut; three failed starts stop in an 18.04 text
  console with the reason.
- Kernel speedo-index fix for modules with CPU speedo ID ≥ 6.
