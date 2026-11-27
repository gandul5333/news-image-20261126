# The World in One Day — 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/gandul5333/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/gandul5333/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

A newspaper-style poster that sums up the world's news of **Thursday 26 November 2026** in one image.

## What's in the picture

- **Lead — Kuwait:** an Iranian drone strike on a Kuwaiti military site kills two Italian technicians; Iran denies any role.
- **Ukraine:** Russian missiles hit a Kyiv shopping centre, wounding seven; Trump tells Putin to "pull back" all military aggression against Europe.
- **Energy:** Houthi drones hit Saudi Arabia's Jazan refinery, and tanker mine claims in the Strait of Hormuz push Brent to its highest since 6 November.
- **Europe:** Spain's Pablo Hernandez de Cos is picked as the next president of the European Central Bank.
- **Britain:** UK net migration falls to 77,000, the lowest since 1997 outside the pandemic.
- **USA:** Thanksgiving storms cut power to more than 800,000 customers; the Macy's parade is postponed for the first time in 100 years.
- **Health:** a cheaper twice-yearly HIV prevention injection reaches Africa.
- **Also today:** Cairo fuel tanker crash kills 31; Bogor mine flood kills 13, 13 missing; Israeli strikes in Gaza kill nine; Ebola cases in DR Congo pass 12,000.

Sources: Reuters, BBC, 26 November 2026. Every event happened or was first reported on this day.

## How it works

`draw_image.py` renders the poster with pure Pillow (system DejaVu fonts, no network) to `entry.png` (1024×1024 PNG). `main.py` copies that image into `$MAKEFUN_OUTPUT_DIR` (default `/output`) and verifies it is a valid PNG, printing its SHA-256 — both grader runs produce byte-identical output.

```sh
python3 draw_image.py        # render entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
