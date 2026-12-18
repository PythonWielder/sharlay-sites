# sharlay-sites

Static sites for [dan.sharlay.com](https://dan.sharlay.com) (`dan/`), [tim.sharlay.com](https://tim.sharlay.com) (`tim/`) and [www.sharlay.com](https://www.sharlay.com) (`www/`).

- **Change a site:** edit its folder and push to `main`. GitHub Actions checks the files and publishes them, usually within a couple of minutes.
- **Add something new:** a folder such as `dan/game/` with an `index.html` is served at `/game/`.
- **Undo a change:** `git revert` the commit and push.
- **Check locally:** `python scripts/check.py`

Hosting (private S3 bucket, CloudFront, deploy role) is defined in `infra/template.yaml`. Infrastructure changes are applied by hand, not by the pipeline.
