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
ExportL3(AlternatingGroup(4), "V4_A_min_L3", 4);;
ExportL3(SymmetricGroup(4), "V4_S_min_L3", 4);;
ExportL3(AlternatingGroup(5), "V5_A_min_L3", 5);;
ExportL3(SymmetricGroup(5), "V5_S_min_L3", 5);;
ExportL3(AlternatingGroup(6), "V6_A_min_L3", 6);;
ExportL3(SymmetricGroup(6), "V6_S_min_L3", 6);;
ExportL3(AlternatingGroup(7), "V7_A_min_L3", 7);;
ExportL3(SymmetricGroup(7), "V7_S_min_L3", 7);;
ExportL3(AlternatingGroup(8), "V8_A_min_L3", 8);;
ExportL3(SymmetricGroup(8), "V8_S_min_L3", 8);;
ExportL3(AlternatingGroup(9), "V9_A_min_L3", 9);;
ExportL3(SymmetricGroup(9), "V9_S_min_L3", 9);;
ExportL3(AlternatingGroup(10), "V10_A_min_L3", 10);;
ExportL3(SymmetricGroup(10), "V10_S_min_L3", 10);;
ExportL3(Image(RegularActionHomomorphism(DihedralGroup(8))), "V8_D8_min_L3", 8);;
ExportL3(Image(RegularActionHomomorphism(QuaternionGroup(8))), "V8_Q8_min_L3", 8);;
ExportL3(Image(RegularActionHomomorphism(SymmetricGroup(3))), "V6_S3_min_L3", 6);;
ExportL3(Image(RegularActionHomomorphism(ElementaryAbelianGroup(4))), "V4_V4_min_L3", 4);;
ExportL3(Image(RegularActionHomomorphism(CyclicGroup(4))), "V4_C4_min_L3", 4);;
QUIT;
