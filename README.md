# World News — Saturday 5 December 2026

A single 1024×1024 newspaper-style image summing up the world's news of
Saturday 5 December 2026: 24 stories across 6 regions, every item sourced.

Top story: a US F-16 went down near the Strait of Hormuz on Friday 4 December;
the pilot was rescued by a US drone boat and is in good condition, while the
cause is disputed (Iran claims friendly fire; the US says it is under
investigation).

## Run

```bash
pip install pillow
python3 main.py   # writes entry.png (deterministic)
```

## Files

- `main.py` — the renderer (Python + PIL, DejaVu Sans system fonts)
- `entry.png` — the submitted image (1024×1024, ~156 KB)

## Sources

Every item was verified against real reporting from Reuters, Al Jazeera,
Kyiv Post, Arab News, WSJ and Dhaka Tribune. The full research note with
per-item sources and date-boundary decisions is kept by the author.

Built for the make.fun `news-image-20261205` bounty ($100 prize pool).
MIT licensed.
