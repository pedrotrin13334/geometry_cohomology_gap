#!/usr/bin/env python3
"""G1f: compile and run the exhaustive algebraic pair-LB census C core
for m=11,13,17 (or supplied ms), writing output/g1f_census_m{m}.tsv and
output/g1f_census_split_m{m}.tsv.

Usage: python3 scripts/g1f_run_census.py [m ...]
"""
import os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BIN = '/tmp/g1f_census_core'
SPLIT_BIN = '/tmp/g1f_census_split_core'
WORDS = os.path.join(ROOT, 'output', 'g1f_canonical_B8_words.txt')


def compile_all():
    subprocess.run(['gcc', '-O3', '-o', BIN,
                    os.path.join(ROOT, 'scripts', 'g1f_census_core.c')], check=True)
    subprocess.run(['gcc', '-O3', '-o', SPLIT_BIN,
                    os.path.join(ROOT, 'scripts', 'g1f_census_split_core.c')], check=True)


def main():
    ms = [int(x) for x in sys.argv[1:]] or [11, 13, 17]
    compile_all()
    for m in ms:
        t0 = time.time()
        out = os.path.join(ROOT, 'output', f'g1f_census_m{m}.tsv')
        subprocess.run([BIN, str(m), WORDS, out], check=True)
        print(f'census m={m} elapsed={time.time()-t0:.1f}s -> {out}', flush=True)
        # split census (root-id / reflection / rotation pair counts)
        out_split = os.path.join(ROOT, 'output', f'g1f_census_split_m{m}.tsv')
        t1 = time.time()
        subprocess.run([SPLIT_BIN, str(m), WORDS, out_split], check=True)
        print(f'split m={m} elapsed={time.time()-t1:.1f}s -> {out_split}', flush=True)


if __name__ == '__main__':
    main()
