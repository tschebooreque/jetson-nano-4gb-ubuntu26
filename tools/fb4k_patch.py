#!/usr/bin/env python3
"""Release 1.1 from 1.0: framebuffer 16 -> 40 MiB so 4K monitors get 3840x2160.

The only functional change is nvidia,fbmem-size of display head dc@54200000 in
the port DTS that the 18.04 bridge turns into the 26.04 DTB at every start.
16 MiB held one 32 bpp buffer up to 2560x1440; tegra_fb_check_var refused
3840x2160 ("FB 16777216 is NOT enough") and X dropped every 4K mode. Since
trial 23 the head sits behind the SMMU, so the buffer comes from ordinary
pages, not the 64 MiB CMA area nvgpu uses. 40 MiB is the kernel default
(DEFAULT_FBMEM_SIZE), enough for 3840x2160 and 4096x2160. Tested on M.0
09.12.2026: greeter 3840x2160@60, glxgears fullscreen + stress-ng stream
90 s, 0 underflows.

Usage: fb4k_patch.py sd|emmc OUTER_ROOT INNER_ROOT
"""
import hashlib, json, subprocess, sys
from pathlib import Path

KIND, OUT, INN = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
assert KIND in ('sd', 'emmc')
pkg = OUT / ('opt/jetson-sd26' if KIND == 'sd' else 'opt/jetson-emmc26')
DTS = 'port/patches/jp5/tegra210-p3448-0000-p3449-0000-b00-r35.dts'
OLD_R, NEW_R = 'oobe-1.0', 'oobe-1.1'
OLD_LINE = '\tnvidia,fbmem-size = <0x1000000>;\n'
NEW_LINE = ('\t/* Release 1.1: 40 MiB (kernel default) so 4K monitors get 3840x2160;\n'
            '\t * behind the SMMU the buffer does not come from the CMA area. */\n'
            '\tnvidia,fbmem-size = <0x2800000>;\n')
FIX = 'display: framebuffer 40 MiB, 4K monitors get 3840x2160 (1.0 stopped at 2560x1440)'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def keep_meta(p, text):
    st = p.stat(); p.write_text(text); p.chmod(st.st_mode & 0o7777)


subprocess.run(['sha256sum', '-c', '--quiet', 'SHA256SUMS'], cwd=pkg, check=True)
dts = pkg / DTS
s = dts.read_text(); assert s.count(OLD_LINE) == 1 and 'fbmem-size = <0x2800000>' not in s
keep_meta(dts, s.replace(OLD_LINE, NEW_LINE))

changed = {dts}
for root in (OUT, INN):
    found = subprocess.run(['grep', '-rlI', OLD_R, str(root / 'etc'), str(root / 'usr/local')]
                           + ([str(pkg / n) for n in ('universal-profile.json',) if (pkg / n).exists()] if root == OUT else []),
                           capture_output=True, text=True).stdout.split()
    for name in found:
        p = Path(name)
        if p.name.endswith('-build.json') or p.name.endswith('-release.json'):
            continue
        keep_meta(p, p.read_text().replace(OLD_R, NEW_R)); changed.add(p)
    b = root / f'etc/jetson-{KIND}-build.json'
    if b.exists():
        j = json.loads(b.read_text()); assert j['build_id'].endswith(OLD_R), j['build_id']
        j['build_id'] = j['build_id'].replace(OLD_R, NEW_R)
        if 'release_name' in j:
            j['release_name'] = j['release_name'].replace('OOBE 1.0', 'OOBE 1.1')
        j['display_fixes'] = [FIX]
        j['previous_release'] = j['build_id'].replace(NEW_R, OLD_R)
        keep_meta(b, json.dumps(j, indent=2) + '\n'); changed.add(b)
r = OUT / f'etc/jetson-{KIND}-release.json'
if r.exists():
    j = json.loads(r.read_text()); assert j['release'].endswith(OLD_R)
    j['previous_release'] = j['release']; j['release'] = j['release'].replace(OLD_R, NEW_R)
    j['includes'].insert(0, '4K monitors: 3840x2160 (framebuffer 40 MiB)')
    keep_meta(r, json.dumps(j, indent=2) + '\n'); changed.add(r)

lines = []
for line in (pkg / 'SHA256SUMS').read_text().splitlines():
    digest, name = line.split('  ', 1)
    p = pkg / name
    lines.append(f'{sha(p)}  {name}' if p in changed else line)
keep_meta(pkg / 'SHA256SUMS', '\n'.join(lines) + '\n')
subprocess.run(['sha256sum', '-c', '--quiet', 'SHA256SUMS'], cwd=pkg, check=True)
left = subprocess.run(['grep', '-rlI', '--exclude=jetson-*-build.json', '--exclude=jetson-*-release.json',
                       'sd26-' + OLD_R + '\\|emmc26-' + OLD_R + '\\|"' + OLD_R + '"',
                       str(OUT / 'etc'), str(OUT / 'usr/local'), str(INN / 'etc'), str(INN / 'usr/local')],
                      capture_output=True, text=True).stdout.split()
assert not left, left
for p in sorted(changed):
    print('changed', p.relative_to(OUT) if OUT in p.parents else 'inner/' + str(p.relative_to(INN)))
print('FB4K_PATCH_PASS', KIND, sha(dts))
