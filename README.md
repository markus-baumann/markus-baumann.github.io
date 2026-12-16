# Markus Baumann

[Research and writing](https://markus-baumann.github.io/)

Edit the site in [eybmits/eybmits.github.io](https://github.com/eybmits/eybmits.github.io).
This repository publishes a copy of the generated site under the new address.
The original GitHub profile, code repositories and project apps stay at their existing URLs.

## Publishing

The **Sync website** workflow checks the original site every hour and publishes changes to GitHub Pages from the `docs` directory on `main`.
Run it manually under [Actions](https://github.com/markus-baumann/markus-baumann.github.io/actions) to refresh immediately.

For a local preview, run these commands in this repository with a clean checkout of the source next to it.

```sh
python3 sync.py ../eybmits.github.io
python3 -m http.server 8000 --directory docs
```

The sync replaces the generated `docs` directory. Make content changes in the original site so both addresses stay up to date.
