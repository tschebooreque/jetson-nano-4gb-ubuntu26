# Writing the SD card image

Board: Jetson Nano Developer Kit (P3449-0000, A02 or B01) with the 4GB SD module (P3448-0000).
Card: 16 GB or larger. A fast card (A1/A2, U3) makes the desktop noticeably faster.

## 1. Download and check

Download all `jetson-nano-sd26-oobe-1.1.img.xz.part-*` files and `SHA256SUMS` from the release, then:

```bash
cat jetson-nano-sd26-oobe-1.1.img.xz.part-* > jetson-nano-sd26-oobe-1.1.img.xz
sha256sum -c SHA256SUMS --ignore-missing
```

## 2. Write

**Any OS:** [balenaEtcher](https://etcher.balena.io/) or Raspberry Pi Imager ("Use custom"),
selecting the `.img.xz` file directly.

**Linux, command line.** Find the card first and make sure it is the right device: everything on it
is erased.

```bash
lsblk -o NAME,SIZE,MODEL,TRAN
xzcat jetson-nano-sd26-oobe-1.1.img.xz | sudo dd of=/dev/sdX bs=8M oflag=direct conv=fsync status=progress
```

Optional read-back check (the image is 14,464,057,344 bytes):

```bash
sudo head -c 14464057344 /dev/sdX | sha256sum
# expected: 633508daedd72869616ecc10ae097aab3b721c98f933f680015f956696702d85
```

## 3. First start

1. Insert the card, connect Ethernet and a monitor if you have them, then power on.
   Use a good 5 V 4 A barrel-jack supply (J48 jumper on) if you plan to use the overclock profile.
2. The board starts the original Ubuntu 18.04 stage first and then switches to Ubuntu 26.04;
   the first start takes several minutes.
3. The XFCE setup wizard asks for language, keyboard, time zone, your user name and password, and
   whether to grow the system to the whole card.

Without a monitor the board still completes its start. Plug a monitor in at any time and the
wizard appears.
