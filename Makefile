GAP ?= gap
GAC ?= gac

ARCH := $(shell $(GAP) -q -A -c 'Print(GAPInfo.Architecture,"\n");' < /dev/null 2>/dev/null)
BINDIR := bin/$(ARCH)
TARGET := $(BINDIR)/geometry_cohomology_gap.so
SOURCES := src/section_profile.c

all: $(TARGET)

$(TARGET): $(SOURCES)
	mkdir -p $(BINDIR)
	$(GAC) -d -o $(TARGET) $(SOURCES)

clean:
	rm -f $(TARGET)

.PHONY: all clean
