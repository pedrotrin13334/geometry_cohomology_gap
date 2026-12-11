# Truncated finite L-presentation of the growing-degree tower at level 3.
# Seeds: a (top S2), a1,s (local S3 at level 2), t (new transposition at level 3).
# psi: a -> a, a1 -> a2, s -> s2, t -> t2.
# Generators at level 3: a,a1,s,a2,s2,t.

F := FreeGroup("a","a1","s","a2","s2","t");
a := F.1; a1 := F.2; s := F.3; a2 := F.4; s2 := F.5; t := F.6;

rels := [
  # Level 2: local S3 and top S2.
  a^2, a1^2, s^2, (a1*s)^3,
  # psi-images at level 3: local S4 old part.
  a2^2, s2^2, (a2*s2)^3,
  # New level-3 local transposition.
  t^2, (s2*t)^3, Comm(a2,t),
  # Wreath relations at level 2: the two S3 copies commute.
  Comm(a1, a*a1*a^-1), Comm(a1, a*s*a^-1),
  Comm(s, a*a1*a^-1), Comm(s, a*s*a^-1),
  # psi-images at level 3: the S4 copies commute.
  Comm(a2, a*a2*a^-1), Comm(a2, a*s2*a^-1),
  Comm(s2, a*a2*a^-1), Comm(s2, a*s2*a^-1),
  # s fixes the first block, so it commutes with all local generators.
  Comm(s,a2), Comm(s,s2), Comm(s,t),
  # The copies at the other blocks commute, including cross terms.
  Comm(t, a*t*a^-1), Comm(t, a1*t*a1^-1),
  Comm(a2, a1*s2*a1^-1), Comm(a2, a1*t*a1^-1),
  Comm(s2, a1*a2*a1^-1), Comm(s2, a1*t*a1^-1),
  Comm(t, a1*a2*a1^-1), Comm(t, a1*s2*a1^-1),
  Comm(a2, a*s2*a^-1), Comm(a2, a*t*a^-1),
  Comm(s2, a*a2*a^-1), Comm(s2, a*t*a^-1),
  Comm(t, a*a2*a^-1), Comm(t, a*s2*a^-1)
];

G := F / rels;
Print("fp group defined\n");
Print("order ", Order(G), "\n");
QUIT;
