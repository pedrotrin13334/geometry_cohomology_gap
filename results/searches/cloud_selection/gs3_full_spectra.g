LoadPackage("geometry_cohomology_gap");;
m := FRMachine(["a","b"], [ [ [], [], [] ], [ [1], [1], [2] ] ], [ (1,2,3), () ]);;
G := SCGroup(m);;
for n in [3,4] do
  P := PcGroup(G,n);
  s := CentralizerSpectrum(P);
  Print("level ", n, " order ", Size(P), " classes ", s.classCount, "\n");
  Print("spectrum ", s.spectrum, "\n");
od;
QUIT;
