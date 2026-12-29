# Golfkeuze

Nederlandstalige keuzehulpen en gidsen voor golfspullen.

- `site/`: de website die Cloudflare publiceert.
- `bron/`: teksten en ontwerp. Voer daar `python3 build.py` uit en kopieer de nieuwe map `site` naar de hoofdmap.

Elke wijziging op `main` komt vanzelf online. De instellingen staan in `wrangler.jsonc`.

De site is verborgen voor zoekmachines via `site/_headers`, tot de regel `X-Robots-Tag: noindex` wordt weggehaald.
