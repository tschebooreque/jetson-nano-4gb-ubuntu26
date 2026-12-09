# Known issues

- **eMMC build:** tested on the Auvidea JN30D with P3448-0002 FAB 401 only.
  The flash kit refuses other SKUs and FABs.
- **Very first SD start without a monitor:** tested on eMMC only. On SD, later starts without
  a monitor followed by plugging HDMI in are tested.
- **Remembered resolution:** XFCE keeps the resolution a user once chose for a monitor; the
  login screen and new users get the monitor's preferred mode.
- **CPU overclock (SD):** experimental; short and 10-hour stability runs only. It needs a strong
  5 V supply and good cooling; it is off unless you enable it.
- 120 Hz and 144 Hz 4K modes are listed by some monitors but exceed the Nano's pixel clock;
  the kernel refuses them.
