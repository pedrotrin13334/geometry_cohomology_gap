SetPrintFormattingStatus("*stdout*", false);;
ExportWreath := function(G, label, mode)
  local d, N, gens, perms, s, t, b, i, j, img, k;
  d := LargestMovedPoint(G); N := d*d; gens := GeneratorsOfGroup(G); perms := [];
  for s in gens do
    img := [];
    for i in [1..d] do for j in [1..d] do Add(img, ((i^s)-1)*d + j); od; od;
    Add(perms, PermList(img));
  od;
  if mode = "min" then
    for t in gens do
      img := [];
      for i in [1..d] do for j in [1..d] do
        if i = 1 then Add(img, (i-1)*d + (j^t)); else Add(img, (i-1)*d + j); fi;
      od; od;
      Add(perms, PermList(img));
    od;
  else
    for b in [1..d] do
      for t in gens do
        img := [];
        for i in [1..d] do for j in [1..d] do
          if i = b then Add(img, (i-1)*d + (j^t)); else Add(img, (i-1)*d + j); fi;
        od; od;
        Add(perms, PermList(img));
      od;
    od;
  fi;
  for k in [1..Length(perms)] do
    Print("ACT\t",label,"\t",d,"\t2\t",k,"\t",JoinStringsWithSeparator(List(ListPerm(perms[k],N),String),","),"\n");
  od;
end;
for d in [4..10] do ExportWreath(AlternatingGroup(d), Concatenation("V",String(d),"_A_min"), "min"); od;
for d in [4..10] do ExportWreath(SymmetricGroup(d), Concatenation("V",String(d),"_S_min"), "min"); od;
ExportWreath(AlternatingGroup(4), "V4_A_all", "all");;
ExportWreath(AlternatingGroup(5), "V5_A_all", "all");;
ExportWreath(AlternatingGroup(10), "V10_A_all", "all");;
ExportWreath(SymmetricGroup(4), "V4_S_all", "all");;
ExportWreath(SymmetricGroup(10), "V10_S_all", "all");;
ExportWreath(Image(RegularActionHomomorphism(DihedralGroup(8))), "V8_D8_min", "min");;
ExportWreath(Image(RegularActionHomomorphism(QuaternionGroup(8))), "V8_Q8_min", "min");;
ExportWreath(Image(RegularActionHomomorphism(SymmetricGroup(3))), "V6_S3_min", "min");;
ExportWreath(Image(RegularActionHomomorphism(ElementaryAbelianGroup(4))), "V4_V4_min", "min");;
ExportWreath(Image(RegularActionHomomorphism(CyclicGroup(4))), "V4_C4_min", "min");;
ExportGrowingAlt := function()
  local A5, A6, g5, g6, N, perms, s, t, i, j, img, k;
  A5 := AlternatingGroup(5); A6 := AlternatingGroup(6);
  g5 := GeneratorsOfGroup(A5); g6 := GeneratorsOfGroup(A6);
  N := 30; perms := [];
  for s in g5 do
    img := [];
    for i in [1..5] do for j in [1..6] do Add(img, ((i^s)-1)*6 + j); od; od;
    Add(perms, PermList(img));
  od;
  for t in g6 do
    img := [];
    for i in [1..5] do for j in [1..6] do
      if i = 1 then Add(img, (i-1)*6 + (j^t)); else Add(img, (i-1)*6 + j); fi;
    od; od;
    Add(perms, PermList(img));
  od;
  for k in [1..Length(perms)] do
    Print("ACT\tgrowing_alt_A6_A5\t30\t2\t",k,"\t",JoinStringsWithSeparator(List(ListPerm(perms[k],N),String),","),"\n");
  od;
end;
ExportGrowingAlt();;
QUIT;
