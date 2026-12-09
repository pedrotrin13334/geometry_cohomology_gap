LoadPackage("geometry_cohomology_gap");;

out := OutputTextFile("results/grigorchuk/spectra.csv", false);;
WriteAll(out, "n,order,classCount,centralizerSize,multiplicity\n");
for n in [1..6] do
    s := GrigorchukSpectrum(n);
    for p in s.spectrum do
        WriteAll(out, Concatenation(
            String(n), ",", String(s.order), ",", String(s.classCount), ",",
            String(p[1]), ",", String(p[2]), "\n"));
    od;
od;
CloseStream(out);
Print("wrote results/grigorchuk/spectra.csv\n");
QUIT;
