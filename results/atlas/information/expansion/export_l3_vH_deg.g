SetPrintFormattingStatus("*stdout*", false);;
ExportL3 := function(G, label, d)
  local N, gens, perms, s, t, i, j, k, img, g;
  N := d*d*d; gens := GeneratorsOfGroup(G); perms := [];
  for s in gens do
    img := [];
    for i in [1..d] do for j in [1..d] do for k in [1..d] do
      Add(img, ((i^s)-1)*d*d + (j-1)*d + k);
    od; od; od;
    Add(perms, PermList(img));
  od;
  for s in gens do
    img := [];
    for i in [1..d] do for j in [1..d] do for k in [1..d] do
      if i = 1 then Add(img, (i-1)*d*d + ((j^s)-1)*d + k);
      else Add(img, (i-1)*d*d + (j-1)*d + k); fi;
    od; od; od;
    Add(perms, PermList(img));
  od;
  for t in gens do
    img := [];
    for i in [1..d] do for j in [1..d] do for k in [1..d] do
      if i = 1 and j = 1 then Add(img, (i-1)*d*d + (j-1)*d + (k^t));
      else Add(img, (i-1)*d*d + (j-1)*d + k); fi;
    od; od; od;
    Add(perms, PermList(img));
  od;
  for g in [1..Length(perms)] do
    Print("ACT\t",label,"\t",N,"\t3\t",g,"\t",JoinStringsWithSeparator(List(ListPerm(perms[g],N),String),","),"\n");
  od;
end;
DEG := @DEG@;;
for i in [1..NrTransitiveGroups(DEG)] do
  H := TransitiveGroup(DEG, i);;
  ExportL3(H, Concatenation("V",String(DEG),"_T",String(i),"_L3"), DEG);
od;
QUIT;
