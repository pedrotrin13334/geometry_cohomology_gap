# Standard Gupta-Sidki 3-group, level-4 class number.
#
# a = (1,1,1) sigma,  b = (a,a,b),  sigma the 3-cycle.
# The level orders are 3, 3^4, 3^9, 3^23.
# Level 3 has 99 classes, level 4 has 14475 classes.

LoadPackage("geometry_cohomology_gap");;
m := FRMachine(["a","b"],
        [ [ [], [], [] ], [ [1], [1], [2] ] ],
        [ (1,2,3), () ]);;
G := SCGroup(m);;

G3 := PcGroup(G, 3);;
Print("level3 order 3^", LogInt(Size(G3),3),
      " classes ", NrConjugacyClasses(G3), "\n");

G4 := PcGroup(G, 4);;
Print("level4 order 3^", LogInt(Size(G4),3), "\n");
Print("level4 classes ", NrConjugacyClasses(G4), "\n");

# eta4 = log(14475/99)/log(3^14)
QUIT;
