# nekoguntai_html

Source for [nekoguntai.dev](https://nekoguntai.dev/), served by GitHub Pages from the `main` branch.

## Layout

```
.
├── CNAME              # nekoguntai.dev
├── .nojekyll          # disables Jekyll processing
├── index.html         # apex landing page
├── css/, js/, assets/ # apex landing page's own styles, script, and marks
├── nekoterm/          # NekoTerm project page
└── sanctuary/         # marketing site for the Sanctuary project
```

The apex (`nekoguntai.dev/`) is the landing page — it introduces the project
family and links out to each subsite. Each top-level subdirectory is a
self-contained subsite; `sanctuary/` is the first.

## Deployment

1. Push to `main`.
2. The Publish static site workflow hashes local stylesheets, scripts, and images referenced in HTML, then deploys the versioned site to GitHub Pages. Pull requests run the same build. New project directories are discovered automatically.
3. DNS: `nekoguntai.dev` apex points at GitHub Pages IPs, and `www` CNAMEs to
   `nekoguntai.github.io`. Full details in
   [GitHub's custom-domain docs](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site).

## Editing the apex or a subsite

The apex and project pages use static HTML and local assets. Open any `.html` file locally or serve the repo root with
`python3 -m http.server 8000`.

To add a new project card to the apex, duplicate the `PROJECT CARD PATTERN`
`<article>` block in `index.html` and follow the inline comment.
