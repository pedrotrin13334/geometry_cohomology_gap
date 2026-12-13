SetPrintFormattingStatus("*stdout*", false);;
ExportWreath := function(G, label)
  local d, N, gens, perms, s, t, i, j, img, k;
  d := LargestMovedPoint(G); N := d*d; gens := GeneratorsOfGroup(G); perms := [];
  for s in gens do
    img := [];
    for i in [1..d] do for j in [1..d] do Add(img, ((i^s)-1)*d + j); od; od;
    Add(perms, PermList(img));
  od;
  for t in gens do
    img := [];
    for i in [1..d] do for j in [1..d] do
      if i = 1 then Add(img, (i-1)*d + (j^t)); else Add(img, (i-1)*d + j); fi;
    od; od;
    Add(perms, PermList(img));
  od;
  for k in [1..Length(perms)] do
    Print("ACT\t",label,"\t",d,"\t2\t",k,"\t",JoinStringsWithSeparator(List(ListPerm(perms[k],N),String),","),"\n");
  od;
end;
for d in [11,12] do
  ExportWreath(AlternatingGroup(d), Concatenation("V",String(d),"_A_min"));
  ExportWreath(SymmetricGroup(d), Concatenation("V",String(d),"_S_min"));
od;
QUIT;
