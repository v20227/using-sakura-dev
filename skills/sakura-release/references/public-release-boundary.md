# Sakura Dev distribution

Use only for this plugin. Work from the repository root. Use Python 3.9+.

- Check source inputs with `python3 -B scripts/release.py source .` and `sh scripts/test-release-scripts.sh .`. Run the workflow tests in a development checkout.
- Build with `sh scripts/build-public-release.sh . "$DEST"` into a new external directory. Run `sh scripts/verify-public-release.sh "$DEST"`. Keep exact shipped paths in scripts/release.py. Refuse linked or missing files. Keep private archives, work records, host settings, development tests and unlisted notes out of the distribution.
- Use the display version in the current headings, changelog and plugin metadata. A local marketplace uses a local path. Do not claim any remote tag exists without checking.
- Verify discovery, identity and actual load at the intended endpoint. Stop at the requested endpoint. Never publish a private development repository or its history as the distribution.
