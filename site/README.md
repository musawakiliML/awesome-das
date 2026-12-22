<!-- # Awesome DAS Website

This directory will contain the Hugo-powered website for Awesome DAS.

The GitHub repository is the primary source for the curated resource collection.

The website will eventually provide:

- Search
- Category navigation
- Resource filtering
- Resource metadata
- Learning paths
- Featured resources
- Responsive documentation
- Community contribution information

The Hugo implementation will be added after the initial resource taxonomy and repository structure have been established. -->
# Awesome DAS website

A dependency-light Hugo website for the Awesome DAS collection. No external theme, backend, database or JavaScript framework.

## Install (macOS)

```bash
brew install hugo
hugo version
python3 --version
```

## Local preview

From the repository root:

```bash
python3 site/sync.py
hugo server --source site
```

Open http://localhost:1313/. Edit Markdown in root `resources/` and rerun `python3 site/sync.py` to refresh the preview. If no root resources directory exists, the sync script uses the bundled examples. Once your real resources directory exists, those examples are ignored.

The script indexes one-line Markdown bullets containing an HTTP(S) link, optionally preceded by author/year. Categories without indexed entries are hidden. Keep entries concise and on one line. The category pages preserve the original Markdown sections.

## GitHub Pages

1. In the existing repo, review the starter's files and copy the `site/` folder and `.github/workflows/hugo.yml` into the root. Do not replace any existing resource files. If a file already exists, merge it intentionally.
2. Set `params.github` in `site/hugo.toml` to the correct GitHub repository URL for local builds. The workflow sets it automatically for deployment.
3. In GitHub, open Settings → Pages, choose GitHub Actions as the source.
4. Commit the new files and push to `main` (or update the workflow branch to match yours).
5. Check Actions → Deploy Awesome DAS. The deployment job reports the live URL.

With a project repository, the address will normally be https://YOUR-USERNAME.github.io/awesome-das/. GitHub Pages provides the correct base URL to the workflow automatically.

## Build

```bash
python3 site/sync.py
hugo --source site --minify
```

The static output is `site/public/`. Never commit the generated files.

## Maintenance

- Curate only in root `resources/`.
- Keep the example files only for standalone previews, or remove them after adopting the real resources.
- The site uses Hugo templates and plain CSS/JS.
- Public list entries link to external sources; no data are hosted here.
- Credits: acknowledge https://github.com/DAS-RCN/awesome-das in your project's README.

