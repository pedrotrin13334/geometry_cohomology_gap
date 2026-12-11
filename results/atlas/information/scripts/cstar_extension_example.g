# The smallest example where the finite C*-algebra does not see the
# extension class:
#   C4 and V4 both have C*-algebra C^4, but 1 -> C2 -> G -> C2 -> 1
#   is nonsplit for C4 and split for V4.
LoadPackage("geometry_cohomology_gap");;
SizeScreen([4096, 1000]);;
DoOne := function(G, name)
  local N, p;
  N := First(NormalSubgroups(G), K -> Size(K) = 2);;
  p := SectionProfileC(G, N, 0);;
  Print("CSTAREXT\t", name, "\t", Size(G), "\t", Size(N), "\t",
        p.minDistinct, "\t", p.complete, "\t", p.cocycleEntropy, "\n");
end;;
DoOne(CyclicGroup(4), "C4");;
DoOne(ElementaryAbelianGroup(4), "V4");;
QUIT;
