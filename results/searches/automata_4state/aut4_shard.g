LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
P2 := [[1,2],[2,1]];;
thr := 500000;;
SHARD := 0;;
NSHARD := 8;;
RunScreen := function()
  local idx, tr, o, trans, M, G, P1, P2g, P3, s1, s2, s3, k1, k2, k3, eta2, eta3;
  idx := 0;
  for tr in Cartesian([1..4],[1..4],[1..4],[1..4],[1..4],[1..4],[1..4],[1..4]) do
    trans := [tr{[1,2]},tr{[3,4]},tr{[5,6]},tr{[7,8]}];
    for o in Cartesian([1,2],[1,2],[1,2],[1,2]) do
      idx := idx + 1;
      if RemInt(idx,NSHARD) = SHARD then
        M := MealyMachine(trans,List(o,b->P2[b]));
        if IsInvertible(M) then
          G := SCGroup(M);
          P1 := PcGroup(G,1);; s1 := Size(P1);; k1 := NrConjugacyClasses(P1);;
          P2g := PcGroup(G,2);; s2 := Size(P2g);;
          if s2 > s1 then
            P3 := PcGroup(G,3);; s3 := Size(P3);;
            k2 := -1;; k3 := -1;;
            if s2 <= thr then k2 := NrConjugacyClasses(P2g); fi;
            if s3 <= thr then k3 := NrConjugacyClasses(P3); fi;
            eta2 := -1;; eta3 := -1;;
            if k1 > 0 and k2 > 0 and s2 > s1 then
              eta2 := Log(1.0*k2/k1)/Log(1.0*s2/s1);
            fi;
            if k2 > 0 and k3 > 0 and s3 > s2 then
              eta3 := Log(1.0*k3/k2)/Log(1.0*s3/s2);
            fi;
            Print("RES|",idx,"|",tr,"|",o,"|[",s1,",",s2,",",s3,"]|[",k1,",",k2,",",k3,"]|",eta2,"|",eta3,"\n");
          fi;
        fi;
      fi;
    od;
  od;
end;;
RunScreen();
QUIT;
