LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
out := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/data/seed_profile_raw.tsv", false);;
J := function(l) return JoinStringsWithSeparator(List(l, String), ","); end;;

BuildChain := function(G)
  local cur, ms, nms, pick, idx, d, factors, dvec, allnormal, method, q;
  cur := G; factors := []; dvec := []; allnormal := true;
  while Size(cur) > 1 do
    ms := MaximalSubgroups(cur);
    nms := Filtered(ms, m -> IsNormal(cur, m));
    if Length(nms) > 0 then
      pick := nms[1];
      idx := Index(cur, pick);
      if IsPrimeInt(idx) then d := 1; else q := FactorGroup(cur, pick); d := Length(MinimalGeneratingSet(q)); fi;
      Add(factors, idx); Add(dvec, d);
      cur := pick;
    else
      idx := Size(cur);
      d := Length(MinimalGeneratingSet(cur));
      Add(factors, idx); Add(dvec, d);
      allnormal := false;
      cur := TrivialSubgroup(cur);
    fi;
  od;
  if allnormal then method := "normal_maximal"; else method := "normal_maximal_plus_simple_composition_fallback"; fi;
  return rec(factors:=factors, factor_d:=dvec, method:=method);
end;;
DoLine := function(name, n, G, class_cap, chain_cap)
  local ord, cl, ab, d2, cen, simple, solv, ming, ch, facs, dvec, method, status;
  ord := Size(G);
  if ord <= class_cap then
    cl := Length(ConjugacyClasses(G));
    ab := J(AbelianInvariants(G));
    d2 := Size(DerivedSubgroup(DerivedSubgroup(G)));
    cen := Size(Center(G));
  else
    cl := 0; ab := "-"; d2 := 0; cen := 0;
  fi;
  if ord <= chain_cap then
    simple := IsSimpleGroup(G);
    solv := IsSolvableGroup(G);
    ch := BuildChain(G);
    facs := J(ch.factors);
    dvec := J(ch.factor_d);
    method := ch.method;
    status := "OK";
    ming := Length(MinimalGeneratingSet(G));
  else
    simple := false; solv := false;
    facs := ""; dvec := ""; method := "CHAIN_ORDER_BOUND"; status := "ORDER_BOUND"; ming := 0;
  fi;
  WriteAll(out, Concatenation("SEEDLINE\t", name, "\t", String(n), "\t",
    String(ord), "\t", String(cl), "\t", String(d2), "\t", ab, "\t",
    String(cen), "\t", String(simple), "\t", String(solv), "\t",
    String(ming), "\t", facs, "\t", dvec, "\t", method, "\t", status, "\n"));
end;;

tr := [[1,1,1],[1,2,1],[2,2,2]];; ou := [(),(1,2,3),(1,2,3)];;
for n in [1..3] do
  if 3^n <= 20000 then
    gens := List([1..3], s -> ActivityPerm(MealyElement(tr, ou, s), n));;
    DoLine("synth_01_76df65d8", n, Group(gens), 100000, 5000);
  else
    WriteAll(out, Concatenation("SEEDLINE\t", "synth_01_76df65d8", "\t", String(n), "\tBOUND\t0\t0\t-\t0\tfalse\tfalse\t0\t\t\tPOINT_BOUND\tPOINT_BOUND\n"));
  fi;
od;
tr := [[3,3,2],[1,1,1],[4,1,1],[3,3,2],[2,2,2]];; ou := [(1,2),(1,2),(2,3),(1,2),(1,2)];;
for n in [1..3] do
  if 3^n <= 20000 then
    gens := List([1..5], s -> ActivityPerm(MealyElement(tr, ou, s), n));;
    DoLine("synth_02_e7b553b6", n, Group(gens), 100000, 5000);
  else
    WriteAll(out, Concatenation("SEEDLINE\t", "synth_02_e7b553b6", "\t", String(n), "\tBOUND\t0\t0\t-\t0\tfalse\tfalse\t0\t\t\tPOINT_BOUND\tPOINT_BOUND\n"));
  fi;
od;
tr := [[3,3,2],[1,5,5],[5,1,1],[3,3,5],[3,3,2]];; ou := [(1,2),(1,2),(2,3),(1,2),(1,2)];;
for n in [1..3] do
  if 3^n <= 20000 then
    gens := List([1..5], s -> ActivityPerm(MealyElement(tr, ou, s), n));;
    DoLine("synth_03_7425d622", n, Group(gens), 100000, 5000);
  else
    WriteAll(out, Concatenation("SEEDLINE\t", "synth_03_7425d622", "\t", String(n), "\tBOUND\t0\t0\t-\t0\tfalse\tfalse\t0\t\t\tPOINT_BOUND\tPOINT_BOUND\n"));
  fi;
od;
tr := [[3,3,2],[1,1,1],[5,5,5],[3,3,2],[4,1,1],[1,1,1]];; ou := [(1,2),(1,2),(2,3),(1,2),(2,3),(1,2)];;
for n in [1..3] do
  if 3^n <= 20000 then
    gens := List([1..6], s -> ActivityPerm(MealyElement(tr, ou, s), n));;
    DoLine("synth_04_20ef5646", n, Group(gens), 100000, 5000);
  else
    WriteAll(out, Concatenation("SEEDLINE\t", "synth_04_20ef5646", "\t", String(n), "\tBOUND\t0\t0\t-\t0\tfalse\tfalse\t0\t\t\tPOINT_BOUND\tPOINT_BOUND\n"));
  fi;
od;
tr := [[1,1,1,1],[1,2,4,5],[6,1,4,2],[4,1,5,5],[1,2,3,4],[5,1,6,2]];; ou := [(),(1,2,3),(1,2,3),(1,2,3),(1,2,3),(1,2,3)];;
for n in [1..3] do
  if 4^n <= 20000 then
    gens := List([1..6], s -> ActivityPerm(MealyElement(tr, ou, s), n));;
    DoLine("synth_05_b96d9a33", n, Group(gens), 100000, 5000);
  else
    WriteAll(out, Concatenation("SEEDLINE\t", "synth_05_b96d9a33", "\t", String(n), "\tBOUND\t0\t0\t-\t0\tfalse\tfalse\t0\t\t\tPOINT_BOUND\tPOINT_BOUND\n"));
  fi;
od;
tr := [[1,1,1,1],[7,1,3,7],[1,6,5,6],[1,2,2,3],[1,2,2,3],[5,1,2,5],[4,1,3,3]];; ou := [(),(1,2,3),(1,2,3),(1,2,3),(1,2,3),(1,2,3),(1,2,3)];;
for n in [1..3] do
  if 4^n <= 20000 then
    gens := List([1..7], s -> ActivityPerm(MealyElement(tr, ou, s), n));;
    DoLine("synth_06_5f29ce83", n, Group(gens), 100000, 5000);
  else
    WriteAll(out, Concatenation("SEEDLINE\t", "synth_06_5f29ce83", "\t", String(n), "\tBOUND\t0\t0\t-\t0\tfalse\tfalse\t0\t\t\tPOINT_BOUND\tPOINT_BOUND\n"));
  fi;
od;
tr := [[1,1,1,1],[2,1,3,3],[1,6,2,4],[1,2,2,2],[1,4,6,6],[3,3,1,6]];; ou := [(),(1,2,3),(1,2,3),(1,2,3),(1,2,3),(1,2,3)];;
for n in [1..3] do
  if 4^n <= 20000 then
    gens := List([1..6], s -> ActivityPerm(MealyElement(tr, ou, s), n));;
    DoLine("synth_07_d83cc363", n, Group(gens), 100000, 5000);
  else
    WriteAll(out, Concatenation("SEEDLINE\t", "synth_07_d83cc363", "\t", String(n), "\tBOUND\t0\t0\t-\t0\tfalse\tfalse\t0\t\t\tPOINT_BOUND\tPOINT_BOUND\n"));
  fi;
od;
CloseStream(out);
QUIT;