<p align="center">
  <img src="assets/logo.svg" alt="Folio" width="560"/>
</p>

<p align="center">
  <a href="https://github.com/tpc-pascal/folio/stargazers"><img src="https://img.shields.io/github/stars/tpc-pascal/folio?label=Stars" alt="Stars"></a>
  <a href="https://github.com/tpc-pascal/folio/releases"><img src="https://img.shields.io/github/v/release/tpc-pascal/folio" alt="Release"></a>
  <a href="https://github.com/tpc-pascal/folio/actions/workflows/ci.yml"><img src="https://github.com/tpc-pascal/folio/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://huggingface.co/spaces/tpc-pascal/folio"><img src="https://img.shields.io/badge/%F0%9F%A4%97%20Space-Folio-yellow" alt="Hugging Face Space"></a>
</p>

> PDF files and cover images added to a GitHub Release are synchronized to the public Folio Space. Do not upload private documents unless you intend to share them there.

Folio turns a folder of PDFs into an interactive 3D bookshelf in your browser.
Run it locally or visit the [hosted Folio Space](https://huggingface.co/spaces/tpc-pascal/folio).

## Library

| Source | Contents | How Folio loads it |
|---|---|---|
| Local `books/` | PDF files | Discovered when the local app starts |
| Local `images/` | Optional cover images matching PDF names | Displayed on the bookshelf |
| GitHub Release `materials.zip` | `books/` and `images/` folders | Downloaded and deployed to the hosted Space |

Local library files and common document/image formats are ignored by Git. The
hosted Space is public; release assets deployed there should be treated as
public.

## Install

Run Folio locally with Python:

```bash
git clone https://github.com/tpc-pascal/folio.git
cd folio
pip install -r hf/requirements.txt
mkdir -p books images
python hf/app.py
```

Open <http://localhost:7860>. Add PDF files to `books/` and optional matching
cover images to `images/`, then restart the app to load the library.

Prefer the hosted version? Open the [Folio Hugging Face Space](https://huggingface.co/spaces/tpc-pascal/folio).

## Releases

Folio uses GitHub Releases to distribute library materials to its hosted Space.
Upload a `materials.zip` containing `books/` and `images/` to a release; the
[`Hugging Face Space` workflow](.github/workflows/hf-space.yml) deploys the app
and syncs those assets. Release assets used by the Space become publicly
available there.

Project versions use SemVer tags (`vX.Y.Z`). The
[`release workflow`](.github/workflows/release.yml) publishes release notes from
the matching [CHANGELOG.md](CHANGELOG.md) section.

## Features

- **Interactive bookshelf** — browse PDFs with optional matching cover art.
- **In-browser reader** — navigate rendered pages with on-screen controls or
  keyboard arrow keys, and use fullscreen for focused reading.
- **Local-first library** — run the app on your machine and keep source library
  files out of Git.
- **Hosted library** — publish a `materials.zip` in a GitHub Release to sync
  books and images to the Folio Space.

## Repo structure

```text
hf/
  app.py               # Gradio app and reader interactions
  bookshelf.py         # PDF discovery and bookshelf rendering
  reader.py            # PDF page rendering with PyMuPDF
  static/              # Reader and bookshelf styles and scripts
tests/                 # Bookshelf and reader tests
scripts/check          # Lint, format, and test commands
.github/workflows/     # CI, release, and Space deployment
books/                 # Local PDF library (ignored by Git)
images/                # Local cover images (ignored by Git)
```

Run the checks used by CI with `./scripts/check`. See
[`CONTRIBUTING.md`](CONTRIBUTING.md) for contribution details and release
instructions.

## Code of Conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md). Report
unacceptable behavior privately through a
[GitHub Security Advisory](https://github.com/tpc-pascal/folio/security/advisories/new)
or via the maintainer's [GitHub profile](https://github.com/tpc-pascal).

## License

MIT — see [LICENSE](LICENSE). See [CREDITS.md](CREDITS.md) for
acknowledgements.
