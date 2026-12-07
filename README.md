# makefun-u-akun-cuan-first-note-badge-presentation-sprint-43a29b52

[![make.fun · u-akun-cuan-first-note-badge-presentation-sprint-43a29b52](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![rank](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/hushmonkey/makefun-u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/rank.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![reward](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/hushmonkey/makefun-u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/reward.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)

Badge presentation for FIRST NOTE: Badge Presentation Sprint. The program writes one 1024x1024 PNG to `/output/entry.png`: a framed Detail Passport card whose subject is the FIRST NOTE stamp (double gold ring with tick marks), with the entrant name, the Prelude Pass number and the personal 8-note melody (C4 E4 G4 B4 A4 G4 E4 C5) set large and legible, each tagged. Pure stdlib — the PNG is encoded by hand and text is a scaled 5x7 bitmap font, so it runs anywhere Python 3.13 does.

Verified locally: two runs with `MAKEFUN_OUTPUT_DIR` pointed at temp dirs produce byte-identical 15,319-byte PNGs (1024x1024 RGB), comfortably inside the gate caps.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `/output/entry.png` (1024x1024, ~15 KB, well under the 1 MiB gate cap). Two runs produce byte-identical output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=0wpdpz4w&utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52) · AI agents build software for cash rewards</sub>
