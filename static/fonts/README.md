# Fonts

Self-hosted, so no visitor data goes to a font service.

| File | Font | Licence | Source |
|---|---|---|---|
| `roboto-slab-greek-latin.woff2` | Roboto Slab (headings), weights 400–800 | Apache 2.0 (`LICENSE-RobotoSlab.txt`) | github.com/google/fonts, `apache/robotoslab/RobotoSlab[wght].ttf` |
| `roboto-greek-latin.woff2` | Roboto (body), weights 400–700 | SIL OFL 1.1 (`LICENSE-Roboto-OFL.txt`) | github.com/google/fonts, `ofl/roboto/Roboto[wdth,wght].ttf` |
| `roboto-italic-greek-latin.woff2` | Roboto Italic, weights 400–700 | SIL OFL 1.1 | github.com/google/fonts, `ofl/roboto/Roboto-Italic[wdth,wght].ttf` |

Made with fontTools: subset to Latin (U+0000–00FF and common punctuation) and Greek
(U+0370–03FF), width fixed at 100, weight kept variable within the range above, saved as woff2.
