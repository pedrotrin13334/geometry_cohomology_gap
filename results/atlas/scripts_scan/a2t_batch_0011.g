LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
JoinL := function(l, sep) local s, i; s := "";; for i in [1..Length(l)] do if i > 1 then s := Concatenation(s, sep); fi; s := Concatenation(s, l[i]); od; return s; end;;
autos := [
rec(id := 2200, trans := [[1,2,2],[2,2,2]], outs := [(1,3,2),(1,2,3)]),
rec(id := 2201, trans := [[1,2,2],[2,2,2]], outs := [(1,3),(1,2,3)]),
rec(id := 2202, trans := [[2,2,2],[2,2,2]], outs := [(),(1,2,3)]),
rec(id := 2203, trans := [[2,2,2],[2,2,2]], outs := [(2,3),(1,2,3)]),
rec(id := 2204, trans := [[2,2,2],[2,2,2]], outs := [(1,2),(1,2,3)]),
rec(id := 2205, trans := [[2,2,2],[2,2,2]], outs := [(1,2,3),(1,2,3)]),
rec(id := 2206, trans := [[2,2,2],[2,2,2]], outs := [(1,3,2),(1,2,3)]),
rec(id := 2207, trans := [[2,2,2],[2,2,2]], outs := [(1,3),(1,2,3)]),
rec(id := 2208, trans := [[1,1,1],[2,2,2]], outs := [(),(1,3,2)]),
rec(id := 2209, trans := [[1,1,1],[2,2,2]], outs := [(2,3),(1,3,2)]),
rec(id := 2210, trans := [[1,1,1],[2,2,2]], outs := [(1,2),(1,3,2)]),
rec(id := 2211, trans := [[1,1,1],[2,2,2]], outs := [(1,2,3),(1,3,2)]),
rec(id := 2212, trans := [[1,1,1],[2,2,2]], outs := [(1,3,2),(1,3,2)]),
rec(id := 2213, trans := [[1,1,1],[2,2,2]], outs := [(1,3),(1,3,2)]),
rec(id := 2214, trans := [[2,1,1],[2,2,2]], outs := [(),(1,3,2)]),
rec(id := 2215, trans := [[2,1,1],[2,2,2]], outs := [(2,3),(1,3,2)]),
rec(id := 2216, trans := [[2,1,1],[2,2,2]], outs := [(1,2),(1,3,2)]),
rec(id := 2217, trans := [[2,1,1],[2,2,2]], outs := [(1,2,3),(1,3,2)]),
rec(id := 2218, trans := [[2,1,1],[2,2,2]], outs := [(1,3,2),(1,3,2)]),
rec(id := 2219, trans := [[2,1,1],[2,2,2]], outs := [(1,3),(1,3,2)]),
rec(id := 2220, trans := [[1,2,1],[2,2,2]], outs := [(),(1,3,2)]),
rec(id := 2221, trans := [[1,2,1],[2,2,2]], outs := [(2,3),(1,3,2)]),
rec(id := 2222, trans := [[1,2,1],[2,2,2]], outs := [(1,2),(1,3,2)]),
rec(id := 2223, trans := [[1,2,1],[2,2,2]], outs := [(1,2,3),(1,3,2)]),
rec(id := 2224, trans := [[1,2,1],[2,2,2]], outs := [(1,3,2),(1,3,2)]),
rec(id := 2225, trans := [[1,2,1],[2,2,2]], outs := [(1,3),(1,3,2)]),
rec(id := 2226, trans := [[2,2,1],[2,2,2]], outs := [(),(1,3,2)]),
rec(id := 2227, trans := [[2,2,1],[2,2,2]], outs := [(2,3),(1,3,2)]),
rec(id := 2228, trans := [[2,2,1],[2,2,2]], outs := [(1,2),(1,3,2)]),
rec(id := 2229, trans := [[2,2,1],[2,2,2]], outs := [(1,2,3),(1,3,2)]),
rec(id := 2230, trans := [[2,2,1],[2,2,2]], outs := [(1,3,2),(1,3,2)]),
rec(id := 2231, trans := [[2,2,1],[2,2,2]], outs := [(1,3),(1,3,2)]),
rec(id := 2232, trans := [[1,1,2],[2,2,2]], outs := [(),(1,3,2)]),
rec(id := 2233, trans := [[1,1,2],[2,2,2]], outs := [(2,3),(1,3,2)]),
rec(id := 2234, trans := [[1,1,2],[2,2,2]], outs := [(1,2),(1,3,2)]),
rec(id := 2235, trans := [[1,1,2],[2,2,2]], outs := [(1,2,3),(1,3,2)]),
rec(id := 2236, trans := [[1,1,2],[2,2,2]], outs := [(1,3,2),(1,3,2)]),
rec(id := 2237, trans := [[1,1,2],[2,2,2]], outs := [(1,3),(1,3,2)]),
rec(id := 2238, trans := [[2,1,2],[2,2,2]], outs := [(),(1,3,2)]),
rec(id := 2239, trans := [[2,1,2],[2,2,2]], outs := [(2,3),(1,3,2)]),
rec(id := 2240, trans := [[2,1,2],[2,2,2]], outs := [(1,2),(1,3,2)]),
rec(id := 2241, trans := [[2,1,2],[2,2,2]], outs := [(1,2,3),(1,3,2)]),
rec(id := 2242, trans := [[2,1,2],[2,2,2]], outs := [(1,3,2),(1,3,2)]),
rec(id := 2243, trans := [[2,1,2],[2,2,2]], outs := [(1,3),(1,3,2)]),
rec(id := 2244, trans := [[1,2,2],[2,2,2]], outs := [(),(1,3,2)]),
rec(id := 2245, trans := [[1,2,2],[2,2,2]], outs := [(2,3),(1,3,2)]),
rec(id := 2246, trans := [[1,2,2],[2,2,2]], outs := [(1,2),(1,3,2)]),
rec(id := 2247, trans := [[1,2,2],[2,2,2]], outs := [(1,2,3),(1,3,2)]),
rec(id := 2248, trans := [[1,2,2],[2,2,2]], outs := [(1,3,2),(1,3,2)]),
rec(id := 2249, trans := [[1,2,2],[2,2,2]], outs := [(1,3),(1,3,2)]),
rec(id := 2250, trans := [[2,2,2],[2,2,2]], outs := [(),(1,3,2)]),
rec(id := 2251, trans := [[2,2,2],[2,2,2]], outs := [(2,3),(1,3,2)]),
rec(id := 2252, trans := [[2,2,2],[2,2,2]], outs := [(1,2),(1,3,2)]),
rec(id := 2253, trans := [[2,2,2],[2,2,2]], outs := [(1,2,3),(1,3,2)]),
rec(id := 2254, trans := [[2,2,2],[2,2,2]], outs := [(1,3,2),(1,3,2)]),
rec(id := 2255, trans := [[2,2,2],[2,2,2]], outs := [(1,3),(1,3,2)]),
rec(id := 2256, trans := [[1,1,1],[2,2,2]], outs := [(),(1,3)]),
rec(id := 2257, trans := [[1,1,1],[2,2,2]], outs := [(2,3),(1,3)]),
rec(id := 2258, trans := [[1,1,1],[2,2,2]], outs := [(1,2),(1,3)]),
rec(id := 2259, trans := [[1,1,1],[2,2,2]], outs := [(1,2,3),(1,3)]),
rec(id := 2260, trans := [[1,1,1],[2,2,2]], outs := [(1,3,2),(1,3)]),
rec(id := 2261, trans := [[1,1,1],[2,2,2]], outs := [(1,3),(1,3)]),
rec(id := 2262, trans := [[2,1,1],[2,2,2]], outs := [(),(1,3)]),
rec(id := 2263, trans := [[2,1,1],[2,2,2]], outs := [(2,3),(1,3)]),
rec(id := 2264, trans := [[2,1,1],[2,2,2]], outs := [(1,2),(1,3)]),
rec(id := 2265, trans := [[2,1,1],[2,2,2]], outs := [(1,2,3),(1,3)]),
rec(id := 2266, trans := [[2,1,1],[2,2,2]], outs := [(1,3,2),(1,3)]),
rec(id := 2267, trans := [[2,1,1],[2,2,2]], outs := [(1,3),(1,3)]),
rec(id := 2268, trans := [[1,2,1],[2,2,2]], outs := [(),(1,3)]),
rec(id := 2269, trans := [[1,2,1],[2,2,2]], outs := [(2,3),(1,3)]),
rec(id := 2270, trans := [[1,2,1],[2,2,2]], outs := [(1,2),(1,3)]),
rec(id := 2271, trans := [[1,2,1],[2,2,2]], outs := [(1,2,3),(1,3)]),
rec(id := 2272, trans := [[1,2,1],[2,2,2]], outs := [(1,3,2),(1,3)]),
rec(id := 2273, trans := [[1,2,1],[2,2,2]], outs := [(1,3),(1,3)]),
rec(id := 2274, trans := [[2,2,1],[2,2,2]], outs := [(),(1,3)]),
rec(id := 2275, trans := [[2,2,1],[2,2,2]], outs := [(2,3),(1,3)]),
rec(id := 2276, trans := [[2,2,1],[2,2,2]], outs := [(1,2),(1,3)]),
rec(id := 2277, trans := [[2,2,1],[2,2,2]], outs := [(1,2,3),(1,3)]),
rec(id := 2278, trans := [[2,2,1],[2,2,2]], outs := [(1,3,2),(1,3)]),
rec(id := 2279, trans := [[2,2,1],[2,2,2]], outs := [(1,3),(1,3)]),
rec(id := 2280, trans := [[1,1,2],[2,2,2]], outs := [(),(1,3)]),
rec(id := 2281, trans := [[1,1,2],[2,2,2]], outs := [(2,3),(1,3)]),
rec(id := 2282, trans := [[1,1,2],[2,2,2]], outs := [(1,2),(1,3)]),
rec(id := 2283, trans := [[1,1,2],[2,2,2]], outs := [(1,2,3),(1,3)]),
rec(id := 2284, trans := [[1,1,2],[2,2,2]], outs := [(1,3,2),(1,3)]),
rec(id := 2285, trans := [[1,1,2],[2,2,2]], outs := [(1,3),(1,3)]),
rec(id := 2286, trans := [[2,1,2],[2,2,2]], outs := [(),(1,3)]),
rec(id := 2287, trans := [[2,1,2],[2,2,2]], outs := [(2,3),(1,3)]),
rec(id := 2288, trans := [[2,1,2],[2,2,2]], outs := [(1,2),(1,3)]),
rec(id := 2289, trans := [[2,1,2],[2,2,2]], outs := [(1,2,3),(1,3)]),
rec(id := 2290, trans := [[2,1,2],[2,2,2]], outs := [(1,3,2),(1,3)]),
rec(id := 2291, trans := [[2,1,2],[2,2,2]], outs := [(1,3),(1,3)]),
rec(id := 2292, trans := [[1,2,2],[2,2,2]], outs := [(),(1,3)]),
rec(id := 2293, trans := [[1,2,2],[2,2,2]], outs := [(2,3),(1,3)]),
rec(id := 2294, trans := [[1,2,2],[2,2,2]], outs := [(1,2),(1,3)]),
rec(id := 2295, trans := [[1,2,2],[2,2,2]], outs := [(1,2,3),(1,3)]),
rec(id := 2296, trans := [[1,2,2],[2,2,2]], outs := [(1,3,2),(1,3)]),
rec(id := 2297, trans := [[1,2,2],[2,2,2]], outs := [(1,3),(1,3)]),
rec(id := 2298, trans := [[2,2,2],[2,2,2]], outs := [(),(1,3)]),
rec(id := 2299, trans := [[2,2,2],[2,2,2]], outs := [(2,3),(1,3)]),
rec(id := 2300, trans := [[2,2,2],[2,2,2]], outs := [(1,2),(1,3)]),
rec(id := 2301, trans := [[2,2,2],[2,2,2]], outs := [(1,2,3),(1,3)]),
rec(id := 2302, trans := [[2,2,2],[2,2,2]], outs := [(1,3,2),(1,3)]),
rec(id := 2303, trans := [[2,2,2],[2,2,2]], outs := [(1,3),(1,3)])
];;

for a in autos do
  trans := a.trans;;
  outs := a.outs;;
  for n in [1..4] do
    t0 := Runtime();;
  g1 := MealyElement(trans, outs, 1);;
  g2 := MealyElement(trans, outs, 2);;
  G1 := ActivityPerm(g1, n);;
  G2 := ActivityPerm(g2, n);;
  GG := Group(G1,G2);;
  gens := [G1,G2];;
  ord := Size(GG);;
  if ord <= 1000000 then
    P := Image(IsomorphismPcGroup(GG));;
    k := Length(ConjugacyClasses(P));;
    ab := AbelianInvariants(P);;
    d2 := Size(DerivedSubgroup(DerivedSubgroup(P)));;
    cen := Size(Center(P));;
    spec := CentralizerSpectrum(P).spectrum;;
    specstr := JoinL(List(spec, x -> Concatenation(String(x[1]), ":",
      String(x[2]))), ";");;
    abstr := JoinL(List(ab, String), ",");;
    t := Runtime() - t0;;
    line := Concatenation(String(a.id), "\t", String(n), "\t",
      String(ord), "\t", String(k), "\t", abstr, "\t", String(d2),
      "\t", String(cen), "\t", specstr, "\t", String(t),
      "\tOK\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_scan/a2t_batch_0011.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
  else
    t := Runtime() - t0;;
    line := Concatenation(String(a.id), "\t", String(n), "\t",
      String(ord), "\t0\t-\t-\t-\t-\t", String(t),
      "\tORDERCAP\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_scan/a2t_batch_0011.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
    break;;
  fi;
  od;
od;
QUIT;
