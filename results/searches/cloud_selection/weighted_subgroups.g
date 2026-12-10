Read("nott_perms_7.g");;
gens := NOTT_GENS;;
for mask in [1..63] do
  inds := [];
  for i in [1..Length(gens)] do
    if QuoInt(mask, 2^(i-1)) mod 2 = 1 then Add(inds, i); fi;
  od;
  H := Group(gens{inds});
  Print("SUB ", mask, " ", inds, " ord ", Size(H), " k ", Length(ConjugacyClasses(H)), "\n");
  if mask mod 8 = 0 then Print("... ", mask, "\n"); fi;
od;
QUIT;
