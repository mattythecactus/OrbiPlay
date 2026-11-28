# OrbiPlay

> A real media player for jailbroken PS4 (GoldHEN). Play your own films,
> shows and music from USB or the internal drive — no server needed.

**Status: v0.1.0-test1 is built. The source is published here; the test PKG is NOT published yet.** It is untested on a console and held back until it has been tested on real hardware. There is no PKG download in this repo.

## Credit — please read first

OrbiPlay is a fork of **[pPlay](https://github.com/Cpasjuste/pplay)** by
**Cpasjuste**, a homebrew video player for Nintendo Switch and PS4. The
playback engine, file browser, menus and most of the player code are his
work. This project exists because he published it as free software — thank
you.

- Original project: https://github.com/Cpasjuste/pplay
- Original author: Cpasjuste
- Changes made in this fork are listed in [CHANGELOG.md](CHANGELOG.md) and
  marked in the git history. Nothing here is presented as original work
  where it is not.

## Licence

**GNU General Public License v3.0 (GPL-3.0)** — same as pPlay. The full text
is in `LICENSE`.

That means: you may use, modify and share this project, but any distributed
copy (including a PKG shared with anyone) must stay GPL-3.0, keep the
copyright notices, and be accompanied by the full source code.

Built with the free [OpenOrbis PS4 Toolchain](https://github.com/OpenOrbis).
PlayStation and PS4 are trademarks of Sony Interactive Entertainment. This
project is not made, endorsed or supported by Sony.

## What it is

A native PS4 homebrew media player (GoldHEN, firmware 9.00) built on
**MPV + FFmpeg**. Browse files on a USB stick or the internal drive, press
X, and watch — with pause, seek, resume, subtitles and track switching.

First test file: a Hobbs & Shaw MP4 (H.264 + AAC) from USB.

## Features

### Inherited from pPlay (in the build — still to be proven on console)
- Plays most formats: MP4, MKV, AVI, MOV, TS/M2TS, WMV, FLV, VOB, MP3,
  FLAC, AAC, OGG, WAV and more (full list in `src/utility.cpp`)
- Software decoding via FFmpeg (MPV), 6 decoder threads
- Subtitles (embedded + external SRT/ASS) via libass, with track switching
- Audio / video / subtitle track menus during playback
- Resume playback per file (position + chosen tracks remembered)
- File browser with cover art / TMDB posters and backdrops
- HTTP + FTP streaming from a server address in `pplay.cfg`
- OSD: pause, seek ±1s / ±10s, stop, progress bar, time
- `mpv.conf` support for tuning playback

### Planned for OrbiPlay
- [ ] v0.1.0: USB playback proven with the Hobbs & Shaw file, stereo audio
  verified on TV, on-screen codec/resolution info, sensible default
  `mpv.conf`, crash logging kept on
- [ ] v0.2: playlists/queue, m3u support, poster grid in the filer,
  chapters on the progress bar, seek previews, R3 playback statistics,
  HEVC/x265 tuning, controller help screen, music mode
- [ ] v0.3+: hardware decode via `sceVideodec2`, DLNA/UPnP renderer, phone
  casting — big pieces, decided after v0.2

## Build

Verified 2026-11-26 for the v0.1.0-test1 build (see
[BUILD-NOTES.md](BUILD-NOTES.md) for the full record, including every
environment fix).

Prerequisites:
- OpenOrbis PS4 Toolchain v0.5.4
- clang + lld, `DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1`, libssl1.1
- CMake 3.28.3, ninja 1.11.1, git
- PS4 builds of **libmpv 0.34.1, FFmpeg 5.0, libass 0.14.0, freetype,
  fribidi, opus, libpng, bzip2, SDL2, curl** — supplied for the test build
  by a user-space PacBrew install (see BUILD-NOTES.md)

Steps (commands as run for v0.1.0-test1; paths are the author's laptop —
adjust them for your own machine):
1. Clone this repo **with submodules** (`--recursive`): libcross2d,
   pscrap, libsmb2.
2. Set up the PacBrew environment (see BUILD-NOTES.md).
3. Configure: `openorbis-cmake -B build-ps4 -G Ninja -DPLATFORM_PS4=ON -DCMAKE_BUILD_TYPE=Release .`
4. Build: `ninja -C build-ps4` (use `-j2` on a small machine; the author's
   laptop needed a thermal guard — see BUILD-NOTES.md).
5. Package to PKG and verify the SHA-256:
   `PkgTool.Core pkg_validate build-ps4/*.pkg`

Packaging quirks (all documented in BUILD-NOTES.md):
- The toolchain's `ps4.cmake` calls `create-gp4 --path`, a flag no
  create-gp4 version supports — `tools/make-gp4.sh` uses `--files`
  instead, and the toolchain's ps4.cmake was patched (line 179) to call it.
- create-gp4's hardcoded gp4 `<rootdir>` omits directories like `skin/`,
  which crashes PkgTool — `tools/fix-gp4-rootdir.py` merges them in.
- pscrap needs a `tmdb.key` file at configure time (TMDB API key, compiled
  in). The test build used a placeholder, so cover-art scraping does not
  work; playback does not need it. `tmdb.key` is gitignored — never commit
  a real key.

Known limits: software decoding only (no `sceVideodec2` yet); HEVC/x265
unproven on console; HTTP/FTP streaming unverified on PS4.

## Install & test (GoldHEN, FW 9.00)

No PKG is published here yet — these steps are for when a test build is
shared privately.

1. Copy the PKG to the PS4 (`/data/pkg/` via GoldHEN FTP, or USB
   `/PS4DATA/pkg/`) and install with GoldHEN Package Installer.
2. Put a test video on a USB stick (FAT32/exFAT), plug it into the PS4.
3. Launch OrbiPlay, browse from `/` to the USB stick, press X on the file.
4. Check: picture + sound, pause, seek ±10s, stop, reopen and resume.
5. If anything crashes, the crash log goes to the kernel log (see
   `src/ps4/crashlog.c`); report the backtrace in an issue.

## Controls

| Button | Does |
|---|---|
| D-pad | Move in lists |
| X | Play / enter folder / select |
| Circle | Back |
| Start / Select | Main menu |
| Down / A (in player) | Show UI |
| Left (in player) | Video / audio / subtitle options |
| Right (in filer) | Jump to fullscreen player |
| Triangle (filer) | Scrape cover art for the highlighted file |

Full controller map TODO once verified on console — pPlay's PS4 controls
are undocumented upstream.

## Roadmap
- **v0.1.0** — private test: USB playback of H.264/AAC, resume, tracks,
  subtitles, stereo audio. Console test first, then fixes.
- **v0.2** — playlists, m3u, poster grid, chapters, seek previews, stats
  overlay, x265 tuning, help screen, music mode.
- **v0.3+** — hardware decode, DLNA, phone casting (decided after v0.2).

## Changelog
- **v0.1.0-test1 (2026-11-26, unreleased, PKG held)** — forked from pPlay
  3.8 (Cpasjuste). Rebrand as OrbiPlay, new title ID ORBP00001, PS4
  package version 0.1. Built for PS4 (GoldHEN, firmware 9.00) with MPV +
  FFmpeg from PacBrew portlibs. Upstream code otherwise unchanged. See
  [CHANGELOG.md](CHANGELOG.md).
