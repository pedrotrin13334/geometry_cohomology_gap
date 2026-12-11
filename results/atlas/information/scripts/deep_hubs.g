LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;
JoinL := function(l, sep) local s, i; s := "";; for i in [1..Length(l)] do if i > 1 then s := Concatenation(s, sep); fi; s := Concatenation(s, l[i]); od; return s; end;;
autos := [
rec(name:="a3_5cc3f2be66", trans:=[[1,1],[1,1],[1,1]], outs:=[(1,2),(),()]),
rec(name:="a3_09103e5838", trans:=[[2,2],[1,1],[1,1]], outs:=[(),(1,2),()]),
rec(name:="a3_7797be5f77", trans:=[[2,2],[3,1],[1,1]], outs:=[(1,2),(),(1,2)]),
rec(name:="a3_49fac96780", trans:=[[1,1],[3,1],[1,1]], outs:=[(1,2),(),()]),
rec(name:="a4b_742f520864", trans:=[[2,2],[4,1],[2,1],[1,1]], outs:=[(),(1,2),(),()]),
rec(name:="a4b_896a84ea76", trans:=[[3,3],[4,3],[1,1],[1,1]], outs:=[(),(),(1,2),()]),
rec(name:="a4b_aaf209b8b6", trans:=[[1,1],[1,1],[1,1],[1,1]], outs:=[(1,2),(),(),()])
];;
for a in autos do
  gs := List([1..Length(a.trans)], i -> MealyElement(a.trans, a.outs, i));;
  for n in [1..8] do
    GG := Group(List(gs, g -> ActivityPerm(g,n)));;
    P := Image(IsomorphismPcGroup(GG));;
    ord := Size(P);;
    if ord <= 200000 then
      k := Length(ConjugacyClasses(P));;
      ab := AbelianInvariants(P);;
      d2 := Size(DerivedSubgroup(DerivedSubgroup(P)));;
      cen := Size(Center(P));;
      spec := CentralizerSpectrum(P).spectrum;;
      specstr := JoinL(List(spec, x -> Concatenation(String(x[1]), ":", String(x[2]))), ";");;
      abstr := JoinL(List(ab, String), ",");;
      Print("DEEP\t", a.name, "\t", n, "\t", ord, "\t", k, "\t", abstr, "\t", d2, "\t", cen, "\t", specstr, "\n");
    else
      Print("DEEP\t", a.name, "\t", n, "\t", ord, "\tCAP\t-\t-\t-\t-\n");
    fi;
  od;
od;
QUIT;
