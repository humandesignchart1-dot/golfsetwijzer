# Golfsetwijzer

Nederlandstalige keuzehulp voor beginnende golfers.

- `site/`: de website die Cloudflare Pages publiceert.
- `bron/`: teksten en ontwerp. Voer daar `python3 build.py` uit en kopieer de nieuwe map `site` naar de hoofdmap.

Cloudflare Pages: geen build command, output directory `site`.

De site is verborgen voor zoekmachines via `site/_headers`, tot de regel `X-Robots-Tag: noindex` wordt weggehaald.
