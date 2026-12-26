# SoutheastCon 2027 review manuscript

Double-blind review draft for the six-page regular-paper submission, Track 7 (Health and Biomedical Engineering).

Files:

- `main.tex` — manuscript source, with author information omitted for double-blind review.
- `references.bib` — bibliography.
- `main.pdf` — compiled five-page review PDF; the results figure is drawn in LaTeX with pgfplots so fonts remain embedded Type 1.
- `IEEEtran.cls`, `IEEEtran.bst` — IEEEtran 1.8b/1.14 redistribution for reproducible local builds.

Build:

```bash
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

Before camera-ready submission, restore author names/affiliations and add the public artifact link. Do not add either to the review manuscript.
