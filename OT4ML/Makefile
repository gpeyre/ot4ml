# Both editions use OT4ML.tex. Separate auxiliary files keep page numbers,
# references, bibliographies and indexes local to each edition.
.PHONY: all full print
all: full print
full: job = OT4ML
print: job = OT4ML-print
print: cspmA.cls

# The publisher's local class declares itself as cspmA. Do not redistribute it.
cspmA.cls:
	@test -f cambridge10by7.cls || { \
	  echo "Place Cambridge's cambridge10by7.cls in OT4ML/ for make print, or run make full." >&2; \
	  exit 1; \
	}
	cp cambridge10by7.cls $@

full print:
	@set -e; \
	out="tmp/editions/$(job)"; mkdir -p "$$out"; \
	typeset_book() { \
	  pdflatex -interaction=nonstopmode -halt-on-error -file-line-error \
	    -jobname="$(job)" -output-directory="$$out" OT4ML.tex > "$$out/console.log" \
	    || { tail -50 "$$out/console.log"; exit 1; }; \
	}; \
	typeset_book; \
	(cd "$$out" && BIBINPUTS="$(CURDIR):" bibtex "$(job)"); \
	for pass in 1 2 3 4; do \
	  (cd "$$out" && makeindex -q -s "$(CURDIR)/ot4ml.ist" "$(job).idx"); \
	  cp "$$out/$(job).idx" "$$out/previous.idx"; \
	  typeset_book; \
	  if cmp -s "$$out/previous.idx" "$$out/$(job).idx" && \
	     ! grep -Eq 'Rerun to get|There were undefined|multiply defined' "$$out/$(job).log"; then \
	    cp "$$out/$(job).pdf" .; \
	    grep 'Output written' "$$out/$(job).log"; exit 0; \
	  fi; \
	done; \
	echo "Check references and index in $$out/$(job).log"; exit 1
