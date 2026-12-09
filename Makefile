GAP ?= gap
GAC ?= gac

ARCH := $(shell $(GAP) -q -A -c 'Print(GAPInfo.Architecture,"\n");' < /dev/null 2>/dev/null)
BINDIR := bin/$(ARCH)
SECTION_TARGET := $(BINDIR)/geometry_cohomology_gap.so
BARCODE_TARGET := $(BINDIR)/gibbs_barcode.so
NOTTINGHAM_TARGET := $(BINDIR)/nottingham.so
TARGETS := $(SECTION_TARGET) $(BARCODE_TARGET) $(NOTTINGHAM_TARGET)

all: $(TARGETS)

$(SECTION_TARGET): src/section_profile.c
	mkdir -p $(BINDIR)
	$(GAC) -d -o $@ src/section_profile.c

$(BARCODE_TARGET): src/gibbs_barcode.c
	mkdir -p $(BINDIR)
	$(GAC) -d -o $@ src/gibbs_barcode.c

$(NOTTINGHAM_TARGET): src/nottingham_classes.c
	mkdir -p $(BINDIR)
	$(GAC) -d -o $@ src/nottingham_classes.c

clean:
	rm -f $(TARGETS)

.PHONY: all clean
