# OrbiPlay

> A real media player for jailbroken PS4 (GoldHEN). Play your own films,
> shows and music from USB or the internal drive — no server needed.
> Suggested name: **OrbiPlay** (Orbis + play). Short, PS4-flavoured, and
> clearly not pPlay. Alternatives if Matty prefers: PSPlay, OrbisPlayer.

**Status: private test build in progress (v0.1.0). Not released. Do not
share or publish until Matty has tested it on his console and signed off.**

## Credit — please read first

OrbiPlay is a fork of **[pPlay](https://github.com/Cpasjuste/pplay)** by
**Cpasjuste**, a homebrew video player for Nintendo Switch and PS4. The
playback engine, file browser, menus and most of the player code are his
work. This project exists because he published it as free software — thank
you.

- Original project: https://github.com/Cpasjuste/pplay
- Original author: Cpasjuste
- Changes made in this fork are listed in [CHANGELOG](#changelog) and marked
  in the git history. Nothing here is presented as original work where it
  is not.

## Licence

**GNU General Public License v3.0 (GPL-3.0)** — same as pPlay. The full text
is in `LICENSE`.

That means: you may use, modify and share this project, but any distributed
copy (including a PKG shared with anyone) must stay GPL-3.0, keep the
copyright notices, and be accompanied by the full source code. See
`RESEARCH.md` in the prep notes for the full licence analysis.

Built with the free [OpenOrbis PS4 Toolchain](https://github.com/OpenOrbis).
PlayStation and PS4 are trademarks of Sony Interactive Entertainment. This
project is not made, endorsed or supported by Sony.

## What it is

A native PS4 homebrew media player (GoldHEN, firmware 9.00) built on
**MPV + FFmpeg**. Browse files on a USB stick or the internal drive, press
X, and watch — with pause, seek, resume, subtitles and track switching.

First test file: Matty's own Hobbs & Shaw MP4 (H.264 + AAC) from USB.

## Features

### Inherited from pPlay (present — must still be proven on console)
- Plays most formats: MP4, MKV, AVI, MOV, TS/M2TS, WMV, FLV, VOB, MP3,
  FLAC, AAC, OGG, WAV and more (full list in `src/utility.cpp`)
- Hardware-free software decoding via FFmpeg (MPV), 6 decoder threads
- Subtitles (embedded + external SRT/ASS) via libass, with track switching
- Audio / video / subtitle track menus during playback
- Resume playback per file (position + chosen tracks remembered)
- File browser with cover art / TMDB posters and backdrops
- HTTP + FTP streaming from a server address in `pplay.cfg`
- OSD: pause, seek ±1s / ±10s, stop, progress bar, time
- `mpv.conf` support for tuning playback

### Planned for OrbiPlay (see FEATURES.md for the full list)
- [ ] v0.1.0: USB playback proven with the Hobbs & Shaw file, stereo audio
  verified on TV, on-screen codec/resolution info, sensible default
  `mpv.conf`, crash logging kept on
- [ ] v0.2: playlists/queue, m3u support, poster grid in the filer,
  chapters on the progress bar, seek previews, R3 playback statistics,
  HEVC/x265 tuning, controller help screen, music mode
- [ ] v0.3+: hardware decode via `sceVideodec2`, DLNA/UPnP renderer, phone
  casting — big pieces, decided after v0.2

## Build (outline — TODO: verify every step on the laptop)

> ⚠️ These steps are **unverified** — pPlay ships no PS4 build
> instructions, and the build has never been run on Matty's laptop yet.
> Treat this section as a checklist, not a proven recipe.

Prerequisites (already on Matty's laptop — verify versions):
- OpenOrbis PS4 Toolchain v0.5.4 at `~/OpenOrbis/PS4Toolchain`
- clang 18.1.3 + lld, `DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1`, libssl1.1
  (same setup as RGB-Controller)
- CMake, ninja, git

Steps (exact commands in `GIT-NOTES.md`):
1. Clone this repo **with submodules** (`--recursive`): libcross2d,
   pscrap, libsmb2.
2. Obtain PS4 builds of **libmpv, FFmpeg, libass, freetype, fribidi,
   opus, libpng, bzip2** — first check whether PacBrew portlibs
   (`ps4-openorbis-portlibs`) already provides them on the laptop. If not,
   cross-build FFmpeg from source using the ps4-cast recipe
   (`portlibs/build-ffmpeg-616.sh`) as the reference, and MPV from source.
3. Configure with CMake + the OpenOrbis toolchain, PS4 target.
4. Build, package to PKG, verify the SHA-256.
5. **Do not publish the PKG or the repo state until Matty tests it and
   signs off.**

Known build risks: MPV/FFmpeg for PS4 are not in this repo; PS4 network
streaming in pPlay is unverified on console; decoding is software-only
(no `sceVideodec2` yet).

## Install & test (GoldHEN, FW 9.00)

1. Copy the PKG to the PS4 (`/data/pkg/` via GoldHEN FTP, or USB) and
   install with GoldHEN Package Installer.
2. Copy the `data` folder to the PS4 internal HDD (per pPlay's install
   note — exact destination TODO to confirm from the built package).
3. Put a test video on a USB stick (FAT32/exFAT), plug it into the PS4.
4. Launch OrbiPlay, browse from `/` to the USB stick, press X on the file.
5. Check: picture + sound, pause, seek ±10s, stop, reopen and resume.
6. If anything crashes, the crash log goes to the kernel log (see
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
  subtitles, stereo audio. Matty tests, reports, we fix.
- **v0.2** — playlists, m3u, poster grid, chapters, seek previews, stats
  overlay, x265 tuning, help screen, music mode.
- **v0.3+** — hardware decode, DLNA, phone casting (decided after v0.2).

## Changelog
- **v0.1.0 (unreleased)** — forked from pPlay 3.8 (Cpasjuste). [List of
  changes to fill in as work lands.]
