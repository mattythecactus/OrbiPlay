# OrbiPlay — git notes

How this repo is organised, and how releases work. The fork was created
2026-11-26 with Matty's go-ahead; the first test PKG (v0.1.0-test1) is
built but **held back — not published** until it has been tested on a
console.

## Repo setup

- This repo is a fork of [Cpasjuste/pplay](https://github.com/Cpasjuste/pplay)
  (GPL-3.0), renamed **OrbiPlay**. The full upstream history is kept, so
  upstream fixes can be pulled in later.
- Remotes:
  - `origin` — this fork: https://github.com/mattythecactus/OrbiPlay.git
  - `upstream` — https://github.com/Cpasjuste/pplay.git
- Never push OrbiPlay changes to upstream.
- Submodules (clone with `--recursive`): libcross2d, pscrap, libsmb2.
  libcross2d is GPL-3.0. The licences of pscrap and libsmb2 are unverified —
  check them before any PKG is distributed.

## Branches

- `main` — only code that has been tested on a console. Releases are cut
  here. (Not used yet — nothing has passed a console test.)
- `dev` — day-to-day work; the default branch for now. Merge to `main`
  only after a console test passes.
- Feature branches off `dev` for bigger pieces (`dev/hw-decode`,
  `dev/dlna`, …) — only if a piece gets big.
- Tags: `v0.1.0-test1`, `v0.1.0-test2`, … for private test PKGs;
  `v0.1.0` only for the first build signed off as releasable. Nothing
  tagged is published without Matty's say-so.

## Commit-message conventions

Short imperative, one line, optional scope prefix (matches the
RGB-Controller history, e.g. "Add Baikal PS4 Slim test note"):
- `Player: ...` / `Filer: ...` / `Build: ...` / `Docs: ...` / `PS4: ...`
- One logical change per commit; never mix a rebrand with a behaviour
  change in one commit (keeps the GPL "mark your changes" duty clean).

## First build (v0.1.0-test1) — status

- Built 2026-11-26 on Matty's laptop (HP EliteBook 2740p, Linux Mint 22.3).
- PKG: `IV0001-ORBP00001_00-ORBP000010010000.pkg`, 34,996,224 bytes,
  SHA-256 `382814e8c42aaccf2f6ada45d78c8c4730c1f962087fa01ec75f82acd6d1b84f`.
- Verified: PKG magic, `pkg_validate` 28 OK, param.sfo reads OrbiPlay /
  ORBP00001 / 0.1. Full record in [BUILD-NOTES.md](BUILD-NOTES.md).
- **PKG held: not attached to any release, not in this repo, not shared.**
  Console test still to do — see the checklist in BUILD-NOTES.md.

## Release-notes template — first private test build (v0.1.0-test1)

```
## OrbiPlay v0.1.0-test1 — PRIVATE TEST BUILD, NOT FOR SHARING

Fork of pPlay 3.8 by Cpasjuste (GPL-3.0). Built for PS4 Slim CUH-2202A,
firmware 9.00, GoldHEN. For Matty's testing only.

PKG: <filename>
SHA-256: <hash>
Size: <bytes>

### What's in it
- pPlay 3.8 as forked, rebranded, title ID ORBP00001
- <list actual changes>

### Test on console
- [ ] Hobbs & Shaw MP4 from USB plays start to finish
- [ ] Pause / seek ±10s / stop
- [ ] Reopen file resumes where it stopped
- [ ] Audio + subtitle track switching
- [ ] Stereo sound on TV

### Known issues
- <fill in from testing>
```

## After the first console test

- Log results in the release notes above; fix, commit, rebuild, retest.
- Only when Matty says the build is good: merge `dev` to `main`, tag it,
  and only then talk about any public release — separate sign-off
  required. The PKG stays held until then.
