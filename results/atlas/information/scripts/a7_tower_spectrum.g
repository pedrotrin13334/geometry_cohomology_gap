# Centralizer spectrum of the A7 wreath tower at level 2.
LoadPackage("geometry_cohomology_gap");;
SizeScreen([4096, 1000]);;
A7 := AlternatingGroup(7);;
W := WreathProduct(A7, A7);;
Print("A7WREATH\t", Size(W), "\t", LargestMovedPoint(W), "\n");
t0 := Runtime();;
s := CentralizerSpectrum(W);;
Print("A7SPEC\tA7_tower\t2\t", Size(W), "\t", Length(ConjugacyClasses(W)),
      "\t", s.spectrum, "\t", Runtime() - t0, "\n");
QUIT;
