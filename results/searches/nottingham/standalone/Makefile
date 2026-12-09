CC ?= gcc
CFLAGS ?= -O3 -march=native

all: nottingham_classes nottingham_omp validate

nottingham_classes: nottingham_classes.c
	$(CC) $(CFLAGS) -o $@ $<

nottingham_omp: nottingham_omp.c
	$(CC) $(CFLAGS) -fopenmp -o $@ $<

validate: validate.c
	$(CC) -O2 -o $@ $<

clean:
	rm -f nottingham_classes nottingham_omp validate
