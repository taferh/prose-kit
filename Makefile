PIECE ?= pieces/example-shacl-ci

.PHONY: check lint build all

check:            ## deterministic checks (incl. Vale) for one piece
	python3 scripts/check.py $(PIECE)

lint:             ## Vale only, human-readable
	vale $(PIECE)/sections

build:            ## assemble sections in outline order -> build/<slug>.md
	python3 scripts/assemble.py $(PIECE)

all:              ## check every piece whose outline is frozen, except pieces with a .ci-skip file
	@status=0; for p in pieces/*/; do \
	  if [ -f $$p/.ci-skip ]; then echo "== $$p (skipped: .ci-skip)"; continue; fi; \
	  if grep -q '^status: frozen' $$p/outline.md 2>/dev/null; then \
	    echo "== $$p"; python3 scripts/check.py $$p || status=1; fi; \
	done; exit $$status
