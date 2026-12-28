# MATRIX Lab Open-Source Software

Source of the MATRIX Research Lab software website, published at <https://matrix-research-lab.github.io/software/>.

The site is a [Quarto](https://quarto.org) website. Rendered output is written to `docs/`, which GitHub Pages serves from the `main` branch.

## Build

The script `render.sh` works from any directory. It uses `quarto` from `PATH` when available, and otherwise the conda environment `quarto` (`conda create -n quarto -c conda-forge quarto`).

```bash
./render.sh            # writes docs/
./render.sh preview    # live preview at http://localhost:8002
```

Pages with executed R code (for example `tools/ancombc.qmd`) are run once and their results are stored in `_freeze/`; they are executed again only when their source changes. R and the packages used in the tutorials are required only for that execution. Stop the live preview before running `./render.sh`.

Keep the folder outside cloud-synchronized locations such as Google Drive: Quarto creates and removes cache files faster than such services can synchronize them.

## Structure

- `index.qmd`: home page. `assets/front.ejs` builds its list of questions from the front matter of the method pages.
- `tools/`: one `.qmd` file per released method, and `index.qmd`, which compares the methods and lists those in development.
- `tutorials/index.qmd`: links to the extended tutorials (in the method pages) and to the package documentation.
- `community.qmd`: the Help page, with the discussion forum and issue trackers.
- `filters/tool-page.lua`: builds the opening of a method page (install box, result figure, "Use it when") from its front matter.
- `figures/`: data and script of the result figures. `python3 figures/make_figures.py` writes the SVG files to `assets/figures/`. Files ending in `-small` are for the home page, and files ending in `-phone` are for narrow screens.
- `assets/`: colors (`theme.scss`), layout (`site.css`), behavior (`site.js`), fonts, seal, and icon.
- `DESIGN.md`: design rules of the site.

## Adding a method

1. Create `tools/<id>.qmd` with the front matter below. The home page updates at the next render.
2. Add the method to the sidebar in `_quarto.yml` and to the table in `tools/index.qmd`.
3. Save `assets/figures/<id>.svg` and `assets/figures/<id>-phone.svg`.

```yaml
title: "Method name"
description: "One sentence stating the purpose."
question: "Which microbial taxa differ between groups?"  # methods with the same question share a row
order: 6                                                 # position on the home page
platforms: ["R", "Python"]
home-figure:                                             # one method per question gives the figure
  file: assets/figures/<id>-small.svg
  alt: "Description of the figure"
install:
  - name: R
    command: ['`BiocManager::install("Package")`']        # or `note:` with a sentence
figure:
  file: ../assets/figures/<id>.svg
  width: 820
  height: 400
  alt: "Description of the figure"
  caption: "What the figure shows."
use-when:
  - "condition;"
use-other:
  - "condition: [Other method](other.qmd)."
```
