# Public GitHub evidence

The dashboard is generated from observed public GitHub responses. It is not a live widget, a proficiency ranking or a fabricated contribution graph.

## Initial snapshot

On 12 December 2026, the public REST response contained seven owned public repositories: seven originals, with Python as the primary language of six and TypeScript of one. This is **repository count by primary language**, not byte volume, independent expertise or personal proficiency. The public contribution calendar supplied 346 daily observations from 1 January to 12 December 2026, totaling 259 contributions. Counts were read from GitHub's own per-day tooltips; colors use GitHub's observed levels. No missing days or unknown counts were converted into zeros.

The unauthenticated public API quota was exhausted before detailed language-byte and recent-event queries could complete. Those initial fields are explicitly unavailable, not inferred. The first image therefore states its count-based language basis. A later successful refresh switches to a separately labelled complete byte-based chart.

## Automated refresh

`Refresh public GitHub evidence` is scheduled daily at 03:17 UTC and supports manual GitHub workflow dispatch. It runs only from main, uses free GitHub Actions and its standard ephemeral token, and has no personal access-token secret. The token can write only this profile repository. No application repository is changed.

The collector bounds repository pagination to 300 public repositories, detailed language requests to 30 original public repositories, public events to 100 returned entries, each response to 3 MiB and each HTTP call to 25 seconds. It queries actual public workflow runs for five showcased applications. Recent events describe only the returned API window, never lifetime activity. Repository language bytes describe file composition, not proficiency. Calendar counts reflect what GitHub exposes publicly and reveal no private repository details.

API failures retain the previous saved snapshot. An unverified/incomplete contribution calendar is labelled unavailable rather than filled. Generated assets are validated and unit-tested before the workflow commits only `data/github-activity.json` and the four activity/calendar SVGs. Bot commits use the GitHub Actions bot identity, not Mohammed's identity. A scheduled update is not claimed as executed until its run is observed.

## Motion and static fallback

The contribution snake follows actual active calendar dates. Its movement and neural/orbital graphics are decorative, not extra activity or model output. Every animated SVG includes a still image and a reduced-motion rule. GitHub does not support embedded applications or JavaScript in a README; there are no WebGL widgets or unsupported interactive charts.

## Reproduce

```powershell
python scripts/build_artwork.py
python scripts/check_profile.py
python -m unittest discover -s tests -v
# Optional network refresh; failure keeps the earlier snapshot:
python scripts/update_activity.py
```

No dependency installation is required for these profile-only scripts. No stored personal credentials are read. Outside GitHub Actions, the collector uses public unauthenticated requests and respects API availability.


## Reference-style presentation update — 13 December 2026

The original bounded `request`, `api` and `collect` functions remain unchanged; `data/collector-logic.sha256.json` protects that source. Only their SVG presentation delegates to `scripts/reference_style.py`. The existing refresh now also commits the two factual statistics-strip SVGs, so repository counts remain synchronized. Authentication, public-only ownership validation, request limits and failure behavior are preserved. A fresh actual public snapshot was collected successfully during this update; exact values and UTC timestamp are in `data/github-activity.json`. No scheduled run is claimed merely because the collector ran locally.
