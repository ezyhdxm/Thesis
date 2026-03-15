PDF = thesis.pdf
TEX = thesis.tex
BASENAME = $(basename $(TEX))
LATEXMK := $(shell command -v latexmk 2>/dev/null)

.PHONY: all pdf quick clean distclean

all: pdf

pdf:
ifdef LATEXMK
	latexmk -pdf $(TEX)
else
	pdflatex -interaction=nonstopmode $(TEX)
	bibtex $(BASENAME)
	pdflatex -interaction=nonstopmode $(TEX)
	pdflatex -interaction=nonstopmode $(TEX)
endif

quick:
	pdflatex -interaction=nonstopmode $(TEX)

clean:
ifdef LATEXMK
	latexmk -c
else
	rm -f $(BASENAME).aux $(BASENAME).bbl $(BASENAME).blg $(BASENAME).fdb_latexmk \
		$(BASENAME).fls $(BASENAME).lof $(BASENAME).log $(BASENAME).lot \
		$(BASENAME).out $(BASENAME).toc
endif

distclean: clean
	rm -f $(PDF)
