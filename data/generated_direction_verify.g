LoadPackage("fr");;
out := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/data/direction_groups_verification.tsv", false);;
Check := function(name, gens, expected_order, expected_k1)
  local G;
  G := Group(gens);
  WriteAll(out, Concatenation(name, "\t", String(Size(G)), "\t", String(expected_order),
    "\t", String(Length(MinimalGeneratingSet(G))), "\t", String(expected_k1), "\n"));
end;;
Check("extrap_A15", [(1,2,3),(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15)], 653837184000, 2);;
Check("extrap_A12_x_C2^5", [(1,2,3)(13,14),(1,3,4,5,6,7,8,9,10,11,12)(15,16),(17,18),(19,20),(21,22)], 7664025600, 5);;
CloseStream(out);
QUIT;