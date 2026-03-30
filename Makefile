PDF = thesis.pdf
TEX = thesis.tex
BASENAME = $(basename $(TEX))
LATEXMK := $(shell command -v latexmk 2>/dev/null)

.PHONY: all pdf quick clean distclean

all: pdf

pdf:
ifdef LATEXMK
	latexmk -pdf -synctex=1 $(TEX)
else
	pdflatex -synctex=1 -interaction=nonstopmode $(TEX)
	bibtex $(BASENAME)
	pdflatex -synctex=1 -interaction=nonstopmode $(TEX)
	pdflatex -synctex=1 -interaction=nonstopmode $(TEX)
endif

quick:
	pdflatex -synctex=1 -interaction=nonstopmode $(TEX)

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
