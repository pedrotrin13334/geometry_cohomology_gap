# Centralizer spectrum of the A4 wreath tower at level 2.
LoadPackage("geometry_cohomology_gap");;
SizeScreen([4096, 1000]);;
A4 := AlternatingGroup(4);;
W := WreathProduct(A4, A4);;
Print("A4WREATH\t", Size(W), "\t", LargestMovedPoint(W), "\n");
t0 := Runtime();;
s := CentralizerSpectrum(W);;
Print("A4SPEC\tA4_tower\t2\t", Size(W), "\t", Length(ConjugacyClasses(W)),
      "\t", s.spectrum, "\t", Runtime() - t0, "\n");
QUIT;
