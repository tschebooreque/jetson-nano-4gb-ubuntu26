# Flashing the eMMC build

Module: Jetson Nano 4GB production module **P3448-0002** (eMMC).
Carrier: tested on the **Auvidea JN30D**. Other carriers are untested.

The flash kit erases the module's eMMC completely. It never writes the QSPI boot flash or eFuses.

## Requirements

- An x86_64 PC with Linux (tested on Ubuntu 26.04), Python 3, Docker, `zstd`, and `sudo`
- A USB cable from the PC to the carrier's recovery USB port
- About 15 GB of free disk space

The kit brings its own Ubuntu 18.04 container with NVIDIA's flashing tools, so you do not need
to install the NVIDIA SDK Manager.

## 1. Download, check and unpack

```bash
cat emmc26-oobe-1.1-flash-kit.tar.zst.part-* > emmc26-oobe-1.1-flash-kit.tar.zst
sha256sum -c SHA256SUMS --ignore-missing
tar --zstd -xf emmc26-oobe-1.1-flash-kit.tar.zst
cd flash-kit
python3 tools/flasher.py verify
```

## 2. Put the Nano into Force Recovery

Power off, then start the module in Force Recovery as described in your carrier's manual
(on the JN30D: hold the recovery button while applying power).
`lsusb` should now show `0955:7f21 NVIDIA Corp. APX`. Connect only one Nano at a time.

## 3. Identify the module

```bash
sudo python3 tools/flasher.py probe
```

The output names the module UID, board ID 3448, SKU 0002 and its hardware revision. The kit only
accepts SKU 0002 with FAB 401, the hardware revision it has been tested with.

## 4. Flash

Pass the UID from the previous step, so that the kit refuses to write any other module:

```bash
sudo python3 tools/flasher.py flash --profile emmc26 --expect-uid 0x<UID-from-probe>
```

Writing takes about six minutes. When it reports `eMMC flash complete`, the Nano restarts by itself
into Ubuntu 26.04 and the setup wizard is ready, with or without a monitor.

> The flasher's progress messages are currently in Russian; an English version is planned.
