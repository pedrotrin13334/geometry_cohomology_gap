LoadPackage("fr");;
# Aleshin automaton, 3 states a,b,c over the binary alphabet {0,1}.
# Transition table and outputs from Vorobets-Vorobets (2007).
# trans[s][i] is the state reached from s on input i (1-based).
# outs[s] is the output permutation on the input letter.
# Wreath recursion: a = (01)(c,b), b = (01)(b,c), c = (a,a).
trans := [[3,2],[2,3],[1,1]];;
outs := [(1,2),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
g3 := MealyElement(trans, outs, 3);;
for n in [1..8] do
  G1 := ActivityPerm(g1,n);;
  G2 := ActivityPerm(g2,n);;
  G3 := ActivityPerm(g3,n);;
  P := Group(G1,G2,G3);;
  sz := Size(P);;
  sol := IsSolvable(P);;
  Print("ALES\t", String(n), "\t", String(sz), "\t", sol, "\n");;
  if not sol then
    cs := CompositionSeries(P);;
    Print("FACTORS\t", String(n), "\t",
          List([1..Length(cs)-1], i -> Size(cs[i]) / Size(cs[i+1])), "\n");;
  fi;;
od;;
QUIT;
