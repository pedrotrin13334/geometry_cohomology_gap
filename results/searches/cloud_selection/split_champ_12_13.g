LoadPackage("fr");;
trans := [[15,15],[16,16],[14,14],[13,13],[11,9],[12,10],[10,12],[9,11],[7,7],[8,8],[6,6],[5,5],[3,1],[4,2],[2,4],[1,3]];;
outs := [(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
pq1 := ActivityPerm(g1, 12);;
pq2 := ActivityPerm(g2, 12);;
pe1 := ActivityPerm(g1, 13);;
pe2 := ActivityPerm(g2, 13);;
Qgrp := Group(pq1, pq2);;
Egrp := Group(pe1, pe2);;
proj := GroupHomomorphismByImagesNC(Egrp, Qgrp, [pe1, pe2], [pq1, pq2]);;
Krn := Kernel(proj);;
Print("kernel ", Size(Krn), "\n");
zk := First(Elements(Krn), x -> x <> ());;
Print("z central on generators ",
      ForAll([pq1, pq2], g -> Comm(zk, g) = ()), "\n");
t := Runtime();;
classes := ConjugacyClasses(Qgrp);;
Print("classes ", Length(classes), " time ", Runtime() - t, "\n");
ident := First([1 .. Length(classes)],
               i -> Representative(classes[i]) = ());;
Print("identity class index ", ident, "\n");
splits := 0;;
tested := 0;;
t := Runtime();;
for i in [2 .. Minimum(32, Length(classes))] do
  if i <> ident then
    q := Representative(classes[i]);;
    qhat := PreImagesRepresentative(proj, q);;
    Cq := Centralizer(Qgrp, q);;
    witness := false;;
    for c in GeneratorsOfGroup(Cq) do
      chat := PreImagesRepresentative(proj, c);;
      if Comm(qhat, chat) = zk then
        witness := true;
        break;
      fi;
    od;
    tested := tested + 1;;
    if not witness then
      splits := splits + 1;
    fi;
    Print("class ", i, " centralizer ", Size(Cq),
          " witness ", witness, " split ", not witness, "\n");
  fi;
od;
Print("count tested ", tested, " witness ", tested - splits,
      " splits ", splits, " total classes ", Length(classes), "\n");
Print("time ", Runtime() - t, "\n");
QUIT;
