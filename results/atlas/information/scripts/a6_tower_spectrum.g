# Centralizer spectrum of the A6 wreath tower at level 2.
LoadPackage("geometry_cohomology_gap");;
SizeScreen([4096, 1000]);;
A6 := AlternatingGroup(6);;
W := WreathProduct(A6, A6);;
Print("A6WREATH\t", Size(W), "\t", LargestMovedPoint(W), "\n");
t0 := Runtime();;
s := CentralizerSpectrum(W);;
Print("A6SPEC\tA6_tower\t2\t", Size(W), "\t", Length(ConjugacyClasses(W)),
      "\t", s.spectrum, "\t", Runtime() - t0, "\n");
QUIT;
