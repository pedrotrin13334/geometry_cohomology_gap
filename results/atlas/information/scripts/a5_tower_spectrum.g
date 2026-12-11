# Attempt at the A5 wreath tower level-2 centralizer spectrum.
LoadPackage("geometry_cohomology_gap");;
SizeScreen([4096, 1000]);;
A5 := AlternatingGroup(5);;
W := WreathProduct(A5, A5);;
Print("A5WREATH\t", Size(W), "\t", LargestMovedPoint(W), "\n");
t0 := Runtime();;
s := CentralizerSpectrum(W);;
Print("A5SPEC\tA5_tower\t2\t", Size(W), "\t", Length(ConjugacyClasses(W)),
      "\t", s.spectrum, "\t", Runtime() - t0, "\n");
QUIT;
