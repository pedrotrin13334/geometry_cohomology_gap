# Level-2 class numbers for the fixed alternating tower A_d wr A_d.
# A4 wr A4 was already computed. A5 wr A5 is included here. A6 wr A6 is
# attempted with the same script when the machine allows it.

Print("FA\t4\t", Size(WreathProduct(AlternatingGroup(4), AlternatingGroup(4))), "\t",
      Length(ConjugacyClasses(WreathProduct(AlternatingGroup(4), AlternatingGroup(4)))), "\n");

Print("FA\t5\t", Size(WreathProduct(AlternatingGroup(5), AlternatingGroup(5))), "\t",
      Length(ConjugacyClasses(WreathProduct(AlternatingGroup(5), AlternatingGroup(5)))), "\n");

Print("FA\t6\t", Size(WreathProduct(AlternatingGroup(6), AlternatingGroup(6))), "\t",
      Length(ConjugacyClasses(WreathProduct(AlternatingGroup(6), AlternatingGroup(6)))), "\n");

QUIT;
