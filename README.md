# sharlay-sites

Static sites for [dan.sharlay.com](https://dan.sharlay.com) (`dan/`), [tim.sharlay.com](https://tim.sharlay.com) (`tim/`) and [www.sharlay.com](https://www.sharlay.com) (`www/`).

- **Change a site:** edit its folder and push to `main`. GitHub Actions checks the files and publishes them, usually within a couple of minutes.
- **Add something new:** a folder such as `dan/game/` with an `index.html` is served at `/game/`.
- **Shared look:** `shared/card.css` is the card layout all three sites use; each site’s `style.css` sets its colors and typefaces. The deploy job copies both into the pages.
- **Undo a change:** `git revert` the commit and push.
- **Preview locally:** `python scripts/preview.py`, then open http://localhost:8000/
- **Check links:** `python scripts/check.py`

Hosting (private S3 bucket, CloudFront, deploy role) is defined in `infra/template.yaml`. Infrastructure changes are applied by hand, not by the pipeline.
