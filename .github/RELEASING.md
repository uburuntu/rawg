# Releasing rawg

1. Update the version in `setup.py`, `rawg/__init__.py`, `rawg/configuration.py`,
   `generate-config.yml` and the README. Merge after Python CI passes.
2. Configure [PyPI Trusted Publishing](https://pypi.org/manage/project/rawg/settings/publishing/)
   for the GitHub repository `uburuntu/rawg`, workflow `pythonpublish.yml`
   and environment `pypi`. Alternatively, set a project-scoped PyPI token in
   the GitHub Actions secret `PYPI_API_TOKEN`. Existing tokens in `PYPI_TOKEN`
   or `PYPI_PASSWORD` take precedence over Trusted Publishing.
3. Publish a stable GitHub release with the tag `vX.Y.Z` at the tested commit.
   The release workflow reruns the tests, builds both packages and checks
   the tag against the installed wheel before uploading to PyPI.
4. Check the release files on PyPI and GitHub. After a successful release
   run, GitHub attaches the same two tested distributions to the release.

To recover missing GitHub assets independently of PyPI, run **Attach
distributions to GitHub release** on `master` with the numeric run ID of the
original release workflow. This requires successful verification jobs, checks
the release tag and never overwrites an existing asset.

If authentication fails before either file is uploaded, correct the publisher
configuration and rerun the failed job. A manual run must target the release
tag. PyPI does not allow replacing previously uploaded distributions.
