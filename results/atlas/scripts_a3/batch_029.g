LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
JoinL := function(l, sep) local s, i; s := "";; for i in [1..Length(l)] do if i > 1 then s := Concatenation(s, sep); fi; s := Concatenation(s, l[i]); od; return s; end;;
autos := [
rec(id := 5800, trans := [[3,1],[3,3],[3,3]], outs := [(),(),(1,2)]),
rec(id := 5801, trans := [[3,1],[3,3],[3,3]], outs := [(1,2),(),(1,2)]),
rec(id := 5802, trans := [[1,2],[3,3],[3,3]], outs := [(),(),(1,2)]),
rec(id := 5803, trans := [[1,2],[3,3],[3,3]], outs := [(1,2),(),(1,2)]),
rec(id := 5804, trans := [[2,2],[3,3],[3,3]], outs := [(),(),(1,2)]),
rec(id := 5805, trans := [[2,2],[3,3],[3,3]], outs := [(1,2),(),(1,2)]),
rec(id := 5806, trans := [[3,2],[3,3],[3,3]], outs := [(),(),(1,2)]),
rec(id := 5807, trans := [[3,2],[3,3],[3,3]], outs := [(1,2),(),(1,2)]),
rec(id := 5808, trans := [[1,3],[3,3],[3,3]], outs := [(),(),(1,2)]),
rec(id := 5809, trans := [[1,3],[3,3],[3,3]], outs := [(1,2),(),(1,2)]),
rec(id := 5810, trans := [[2,3],[3,3],[3,3]], outs := [(),(),(1,2)]),
rec(id := 5811, trans := [[2,3],[3,3],[3,3]], outs := [(1,2),(),(1,2)]),
rec(id := 5812, trans := [[3,3],[3,3],[3,3]], outs := [(),(),(1,2)]),
rec(id := 5813, trans := [[3,3],[3,3],[3,3]], outs := [(1,2),(),(1,2)]),
rec(id := 5814, trans := [[1,1],[3,3],[3,3]], outs := [(),(1,2),(1,2)]),
rec(id := 5815, trans := [[1,1],[3,3],[3,3]], outs := [(1,2),(1,2),(1,2)]),
rec(id := 5816, trans := [[2,1],[3,3],[3,3]], outs := [(),(1,2),(1,2)]),
rec(id := 5817, trans := [[2,1],[3,3],[3,3]], outs := [(1,2),(1,2),(1,2)]),
rec(id := 5818, trans := [[3,1],[3,3],[3,3]], outs := [(),(1,2),(1,2)]),
rec(id := 5819, trans := [[3,1],[3,3],[3,3]], outs := [(1,2),(1,2),(1,2)]),
rec(id := 5820, trans := [[1,2],[3,3],[3,3]], outs := [(),(1,2),(1,2)]),
rec(id := 5821, trans := [[1,2],[3,3],[3,3]], outs := [(1,2),(1,2),(1,2)]),
rec(id := 5822, trans := [[2,2],[3,3],[3,3]], outs := [(),(1,2),(1,2)]),
rec(id := 5823, trans := [[2,2],[3,3],[3,3]], outs := [(1,2),(1,2),(1,2)]),
rec(id := 5824, trans := [[3,2],[3,3],[3,3]], outs := [(),(1,2),(1,2)]),
rec(id := 5825, trans := [[3,2],[3,3],[3,3]], outs := [(1,2),(1,2),(1,2)]),
rec(id := 5826, trans := [[1,3],[3,3],[3,3]], outs := [(),(1,2),(1,2)]),
rec(id := 5827, trans := [[1,3],[3,3],[3,3]], outs := [(1,2),(1,2),(1,2)]),
rec(id := 5828, trans := [[2,3],[3,3],[3,3]], outs := [(),(1,2),(1,2)]),
rec(id := 5829, trans := [[2,3],[3,3],[3,3]], outs := [(1,2),(1,2),(1,2)]),
rec(id := 5830, trans := [[3,3],[3,3],[3,3]], outs := [(),(1,2),(1,2)]),
rec(id := 5831, trans := [[3,3],[3,3],[3,3]], outs := [(1,2),(1,2),(1,2)])
];;
for a in autos do
  trans := a.trans;;
  outs := a.outs;;
  g1 := MealyElement(trans, outs, 1);;
  g2 := MealyElement(trans, outs, 2);;
  g3 := MealyElement(trans, outs, 3);;
  for n in [1..4] do
    t0 := Runtime();;
    GG := Group(ActivityPerm(g1, n), ActivityPerm(g2, n),
                ActivityPerm(g3, n));;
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
      outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_a3/batch_029.tsv", true);;
      WriteAll(outstream, line);;
      CloseStream(outstream);;
    else
      t := Runtime() - t0;;
      line := Concatenation(String(a.id), "\t", String(n), "\t",
        String(ord), "\t0\t-\t-\t-\t-\t", String(t),
        "\tORDERCAP\n");;
      outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_a3/batch_029.tsv", true);;
      WriteAll(outstream, line);;
      CloseStream(outstream);;
      break;;
    fi;
  od;
od;
QUIT;
