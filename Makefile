# Follows the googlefonts-project-template Makefile. Rondel's sources are generated
# by sources/build_rondel.py, so `make build` runs sources/build.sh, which writes the
# UFOs and then runs gftools builder on every sources/config*.yaml.
#
# build, test, qa, proof, images and update are shared by every font family repo: they
# come from font-tools (https://github.com/q78717/font-tools), whose `font-tools makefile`
# writes them to .font-tools.mk from the version pinned in requirements.txt.
FAMILY = Rondel
SOURCES = sources/build_rondel.py sources/build_specimen.py sources/specimen_template.html sources/tools/monogram_cases.json $(wildcard sources/config*.yaml)
GF_FONTS = fonts/ttf/Rondel-Regular.ttf
UNIVERSAL_FONTS = fonts/ttf/RondelRing-Regular.ttf fonts/ttf/RondelCoin-Regular.ttf

# One build venv shared by all the font repos: ../.venv-fonts when it exists, else
# ./venv (what CI uses). Same for the FontBakery venv: ../.venv-fonts-qa or ./venv-test.
FONT_VENV ?= $(if $(wildcard ../.venv-fonts/bin/python),../.venv-fonts,venv)
FONT_QA_VENV ?= $(if $(wildcard ../.venv-fonts-qa/bin/python),../.venv-fonts-qa,venv-test)
override FONT_VENV := $(abspath $(FONT_VENV))
override FONT_QA_VENV := $(abspath $(FONT_QA_VENV))

help:
	@echo "###"
	@echo "# Build targets for $(FAMILY)"
	@echo "###"
	@echo
	@echo "  make build:  Builds the fonts and places them in the fonts/ directory"
	@echo "  make test:   Tests the fonts with fontspector"
	@echo "  make qa:     Tests the fonts with FontBakery (googlefonts + universal)"
	@echo "  make proof:  Creates HTML proof documents in the out/proof/ directory"
	@echo "  make images: Creates PNG specimen images in the documentation/ directory"
	@echo
	@echo "  venv: $(FONT_VENV)"
	@echo

venv: $(FONT_VENV)/touchfile

$(FONT_VENV)/touchfile: requirements.txt
	test -d $(FONT_VENV) || python3 -m venv $(FONT_VENV)
	$(FONT_VENV)/bin/pip install -Ur requirements.txt
	touch $@

.font-tools.mk: $(FONT_VENV)/touchfile
	$(FONT_VENV)/bin/font-tools makefile > $@

clean:
	rm -rf venv build.stamp out .font-tools.mk
	find . -name "*.pyc" -not -path "*/venv*" -delete

ifneq ($(filter-out help venv clean,$(MAKECMDGOALS)),)
include .font-tools.mk
endif

.PHONY: help venv clean
