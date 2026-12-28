# Design of the software site

**Audience.** Scientists choosing, installing, learning, and citing a method.
**Idea.** The results of the lab's own methods are the only decoration. Everything else is quiet.

## Rules

- The home page lists questions. Under each question are the tools that answer it and one small figure of a real tutorial result.
- Every tool page opens with the name, a one-sentence purpose, the install command, one large result figure, and when to use the method or another one.
- Say "microbial taxa" in questions and purposes. Say "multiple omics layers" for the question; say "two omics layers" where the input of TriGer is described.
- The site name is "MATRIX Lab Open-Source Software", followed by the red seal 開源 ("open source"). The seal appears only there.
- Say "open source", not "free".
- A method in development is listed on the Tools page and has no page of its own until its release.

## Color (`assets/theme.scss`)

| Role | Value |
|---|---|
| text | `#1d2a31` |
| muted text | `#586670` |
| lines | `#dfe4e7` |
| page | `#ffffff` |
| quiet background: code, install box, footer | `#f5f7f8` |
| accent: links and the current item only | `#17686e` |
| figures, positive | `#d8604f` |
| figures, negative | `#23868d` |
| seal only | `#b5382a` |

## Type

IBM Plex Sans (400, 500, 600) and IBM Plex Mono for code, stored in `assets/fonts/`. Chosen for technical text: clear numerals, Greek letters, and a matching code face. Sizes: 48 page title, 26 section, 21 subsection, 20 lead, 17 body, 16 navigation, 15 small and code.

## Layout

Container 1264 px. Text lines at most 70 characters. Spacing 4, 8, 12, 16, 24, 32, 48, 64, 96 px. Groups are separated by space and thin lines, not by boxes.

## Motion

None.

## Accepted exceptions

- In the tutorials, headings go from level 2 to level 4, because level 3 is used for the language tabs.
- Plots inside the tutorials keep the colors of the code that visitors see and run.
