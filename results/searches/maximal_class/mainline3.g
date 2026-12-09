# The p = 3 maximal class main line.
# Builds G_n from the uniform pc presentation and verifies
# k(G_n) = 3^(n-2) + 8.

MainLine := function(n)
  local names, F, g, rels, i, j;
  names := List([1..n], i -> Concatenation("F", String(i)));
  F := FreeGroup(IsSyllableWordsFamily, names);
  g := GeneratorsOfGroup(F);
  rels := [ g[1]^3 ];
  if n >= 4 then
    for j in [2..n-3] do
      Add(rels, g[j]^3 / (g[j+2]^2 * g[j+3]));
    od;
    Add(rels, g[n-2]^3 / g[n]^2);
  else
    Add(rels, g[2]^3);
  fi;
  Add(rels, g[n-1]^3);
  Add(rels, g[n]^3);
  Add(rels, Comm(g[2],g[1]) / g[3]);
  for j in [3..n-1] do
    Add(rels, Comm(g[j],g[1]) / g[j+1]);
  od;
  Add(rels, Comm(g[n],g[1]));
  for j in [2..n] do
    for i in [2..j-1] do
      Add(rels, Comm(g[j],g[i]));
    od;
  od;
  return PcGroupFpGroup(F / rels);
end;

for n in [3..12] do
  G := MainLine(n);
  Print("n=", n,
        " size=", Size(G),
        " classes=", NrConjugacyClasses(G),
        " predicted=", 3^(n-2) + 8,
        "\n");
od;
QUIT;
