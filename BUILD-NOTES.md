# OrbiPlay — BUILD-NOTES.md

Private test build v0.1.0-test1, built 2026-11-26 (AWST) on Matty's laptop
(HP EliteBook 2740p, Linux Mint 22.3, 4 GB RAM). **UNTESTED on a console.**
Source published to GitHub 2026-11-26 (mattythecactus/OrbiPlay, `dev`
branch); the PKG is **held back — not published, not in the repo.**

## The PKG (deliverable)

- Path: `~/orbibuild/OrbiPlay/build-ps4/IV0001-ORBP00001_00-ORBP000010010000.pkg`
- Size: 34,996,224 bytes (33.4 MB)
- SHA-256: `382814e8c42aaccf2f6ada45d78c8c4730c1f962087fa01ec75f82acd6d1b84f`
- PKG magic: `\x7FCNT` (correct PS4 PKG header)
- param.sfo (extracted from the PKG, entry 9): TITLE "OrbiPlay",
  TITLE_ID ORBP00001, VERSION 0.1, CONTENT_ID
  IV0001-ORBP00001_00-ORBP000010010000, CATEGORY gde, SYSTEM_VER 0x3fc (9.00)
- `PkgTool.Core pkg_validate`: 28 [OK] lines — hashes and signatures pass.
- Inner PFS: 10 dirs, 27 files (eboot.bin, sce_sys/*, sce_module/*, skin/*).
- eboot.bin: 30,993,120 bytes.

Chain-proving build (as-is pPlay 3.8, PPLA00001) was also built and validated
first, then deleted after the rebrand rebuild; its SHA-256 was
`5645fcec53a1b5b32706f3a66535806c788d23cbcb1b7dd601b34394331650a8`.

## What was built

Fork of pPlay 3.8 by Cpasjuste (commit 0399546, submodules libcross2d
4da9922, libsmb2 4f549fc, pscrap adaf274), rebranded OrbiPlay, GPL-3.0.
Local git branch `dev`, 4 commits; fork created on GitHub 2026-11-26
(mattythecactus/OrbiPlay), `dev` pushed, no tags pushed, no release:
1. `deded6a` Fork pPlay 3.8 as OrbiPlay, credit Cpasjuste (empty marker commit)
2. `5cea72e` Docs: README from draft, add CHANGELOG
3. `0d537b2` PS4: rebrand to OrbiPlay, title ID ORBP00001 (tag v0.1.0-test1, local only)
4. `Docs: README, git notes and build notes for GitHub publish`

## Dependencies (all PS4 builds, OpenOrbis / PacBrew)

PacBrew user-space install in `~/pacbrew` (1.6 GB), repo
https://pacman.mydedibox.fr/pacbrew/packages/ — libmpv 0.34.1, FFmpeg 5.0
(avcodec/avformat/avfilter/avutil/swscale/swresample), libass 0.14.0,
freetype 2.10.1, libfribidi 1.0.4, libopus 1.3, libpng 1.6.37, bzip2 1.0.6,
SDL2, curl 7.80.0. Toolchain: PacBrew clang 12 + OpenOrbis headers 0.5.2.
Matty's 0.5.4 toolchain (`~/OpenOrbis/PS4Toolchain`) was NOT modified;
PkgTool.Core + create-gp4 were copied from it into the PacBrew prefix.

## Build environment fixes (all local, documented here)

- `~/orbibuild/env.sh` — PacBrew env with HOME prefix (stock ps4vars.sh
  hardcodes /opt/pacbrew); exports LD_LIBRARY_PATH for the extracted
  cmake/ninja; CXXFLAGS adds `-include stdlib.h` (PacBrew math.h lacks
  ::abs, libc++ <cmath> requires it).
- cmake 3.28.3 + ninja 1.11.1 + pacman 6.0.2 extracted user-space
  (apt-get download + dpkg-deb -x) to `~/orbibuild/tools/extracted/`
  (no sudo on the laptop). Wrappers in `~/orbibuild/tools/bin/`.
- PacBrew .pc/.la/config files hardcode /opt/pacbrew; sed-fixed (twice —
  first pass used the wrong prefix) to
  /home/matt/pacbrew/opt/pacbrew/ps4/openorbis across 80 files.
- `tools/make-gp4.sh` — ps4.cmake add_pkg calls create-gp4 with
  `--path`, which NO create-gp4 version supports (both 0.5.4 and PacBrew
  binaries take `--files` only). Script lists pkgdir files and calls
  create-gp4 --files. The toolchain's ps4.cmake line 179 was patched to
  call it (the patched file is the PacBrew copy at
  `~/pacbrew/opt/pacbrew/ps4/openorbis/cmake/ps4.cmake`, not this repo).
- `tools/fix-gp4-rootdir.py` — create-gp4 emits a hardcoded
  <rootdir> (sce_sys, sce_module, assets/*) that omits dirs like skin/;
  PkgTool then crashes ("Sequence contains no elements"). Script merges
  the dirs implied by the <files> list into <rootdir>. Called by make-gp4.sh.
- `tmdb.key` — pscrap requires this file at configure time (TMDB API key,
  compiled in). Placeholder file with `ORBIPLAY_TEST_NO_KEY` was created;
  cover-art scraping will NOT work until a real TMDB key is added.
  Playback does not need it. (File is gitignored upstream.)
- `~/orbibuild/build-guarded.sh` — runs `ninja -j2` under setsid with a
  thermal guard (SIGSTOP whole process group at >=95C across all tempN
  sensors, SIGCONT below 80C; logs PAUSED/RESUMED to build-ps4/build.log).
  Guard paused the build several times (101-102C spikes); laptop survived.
- One transient failure: ninja's build.ninja regeneration failed once
  with "Invalid character escape" in a `reset_linker_wrapper_flag`
  callback after the CMakeLists edit; a manual reconfigure fixed it
  (rc=0) and the rebuild then succeeded. If it recurs, re-run the
  configure command below by hand before ninja.

## Exact rebuild commands (on the laptop)

```sh
. ~/orbibuild/env.sh
cd ~/orbibuild/OrbiPlay
$OPENORBIS/usr/bin/openorbis-cmake -B build-ps4 -G Ninja -DPLATFORM_PS4=ON -DCMAKE_BUILD_TYPE=Release .
~/orbibuild/build-guarded.sh
# PKG lands in build-ps4/IV0001-ORBP00001_00-ORBP000010010000.pkg
```

Verify after a rebuild:
```sh
sha256sum build-ps4/*.pkg
DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1 $OPENORBIS/bin/linux/PkgTool.Core pkg_validate build-ps4/*.pkg
```

## UNTESTED — Matty must test on his Baikal PS4 Slim, FW 9.00, GoldHEN

- [ ] Install: copy the PKG to USB `/PS4DATA/pkg/` or FTP to `/data/pkg/`,
      install with GoldHEN Package Installer. (The PKG was copied to the
      PS4 drive's PS4DATA/pkg/ folder on 2026-11-26 ~23:40, hash
      re-verified, alongside the Hobbs & Shaw MP4 and the RGB-Controller
      1.6.0 PKG.)
- [ ] Launch OrbiPlay, browse from `/` to the USB stick, play
      `~/Videos/Hobbs-And-Shaw-2019.mp4` (H.264 720x576 25fps + AAC stereo,
      2h11m) from USB — the acceptance test. Check picture + sound.
- [ ] Pause / seek +/-10s / stop; reopen the file and check resume.
- [ ] Audio + subtitle track switching; stereo sound on TV.
- [ ] If it crashes, the crash log goes to the kernel log
      (see src/ps4/crashlog.c); report the backtrace.

## Known limits

- Software-only decoding (no sceVideodec2 hardware decode); 6 decoder
  threads. HEVC/x265 is UNPROVEN on console — H.264 is the tested target.
- HTTP/FTP streaming from pplay.cfg is UNVERIFIED on PS4.
- Cover-art/TMDB scraping does NOT work (placeholder tmdb.key).
- In-app text/icon may still say "pplay" in places (upstream strings and
  the skin/icon0.png are pPlay's); only the package title, title ID and
  version were rebranded. A new icon is a later task.
- Submodule licences: libcross2d is GPL-3.0; pscrap and libsmb2 licences
  are UNVERIFIED — check before any public release. Fork stays GPL-3.0.
- Do NOT copy JellyFin-PS4's USB approach (GoldHEN Plugins SDK — off-limits).
  pPlay's plain-filesystem IO is the route used here.
