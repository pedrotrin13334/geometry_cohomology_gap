# Level-2 truncation of the finite L-presentation.
F := FreeGroup("a","a1","s");
a := F.1; a1 := F.2; s := F.3;
rels := [a^2, a1^2, s^2, (a1*s)^3,
         Comm(a1, a*a1*a^-1), Comm(a1, a*s*a^-1),
         Comm(s, a*a1*a^-1), Comm(s, a*s*a^-1)];
G := F/rels;
Print("LEVEL2\t", Order(G), "\n");
QUIT;
