TARGET = agent-readable-web-whitepaper

.PHONY: all pdf clean-aux clean check-log

all: pdf

pdf: $(TARGET).pdf

$(TARGET).pdf: $(TARGET).tex preamble.tex mybib.bib
	pdflatex -interaction=nonstopmode -halt-on-error $(TARGET).tex
	bibtex $(TARGET)
	pdflatex -interaction=nonstopmode -halt-on-error $(TARGET).tex
	pdflatex -interaction=nonstopmode -halt-on-error $(TARGET).tex

check-log: $(TARGET).log
	@grep -E "Warning|Overfull|Error|!" $(TARGET).log || echo "Clean build: no warnings or overfull boxes."

clean-aux:
	rm -f $(TARGET).aux $(TARGET).bbl $(TARGET).blg $(TARGET).fdb_latexmk \
	      $(TARGET).fls $(TARGET).lof $(TARGET).log $(TARGET).lot \
	      $(TARGET).out $(TARGET).synctex.gz $(TARGET).toc

clean: clean-aux
	rm -f $(TARGET).pdf
