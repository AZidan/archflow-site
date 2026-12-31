# archflowai.dev

The website for [Archflow](https://github.com/AZidan/archflow), an open-source framework for spec-driven development with AI coding agents.

This repository holds only the site. The framework, its installer and its issue tracker are in [AZidan/archflow](https://github.com/AZidan/archflow).

## How it is published

GitHub Pages builds the `main` branch from the repository root with Jekyll and serves it at [archflowai.dev](https://archflowai.dev). Everything at the root is published unless `_config.yml` excludes it.

| Path | What it is |
| --- | --- |
| `index.html` | The homepage. It has no front matter, so Jekyll copies it as written |
| `guides/`, `compare/`, `reference/` | Markdown pages rendered with `_layouts/guide.html` |
| `assets/`, `images/` | Styles, video and images |
| `sitemap.xml`, `robots.txt` | Maintained by hand |

## Preview locally

```bash
bundle install
bundle exec jekyll serve
```

## Checks

```bash
pip install pytest pyyaml
python -m pytest tests -q
```

Three checks compare the site with the plugin: the commands it ships and its version. They need a checkout of the Archflow repository, either as a sibling folder named `archflow` or at the path in `ARCHFLOW_REPO`. Without one they are skipped locally, and CI always runs them.

When Archflow ships a release, update `softwareVersion` in `index.html` and add any new command to the homepage list.

## License

MIT. See [LICENSE](LICENSE).
