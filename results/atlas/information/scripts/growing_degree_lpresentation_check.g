idx := function(i,j,k) return (i-1)*12+(j-1)*4+k; end;

aImg := [1..24];
for j in [1..3] do
  for k in [1..4] do
    aImg[idx(1,j,k)] := idx(2,j,k);
    aImg[idx(2,j,k)] := idx(1,j,k);
  od;
od;
a := PermList(aImg);

a1Img := [1..24];
for k in [1..4] do
  a1Img[idx(1,1,k)] := idx(1,2,k);
  a1Img[idx(1,2,k)] := idx(1,1,k);
od;
a1 := PermList(a1Img);

sImg := [1..24];
for k in [1..4] do
  sImg[idx(1,2,k)] := idx(1,3,k);
  sImg[idx(1,3,k)] := idx(1,2,k);
od;
s := PermList(sImg);

a2Img := [1..24];
a2Img[idx(1,1,1)] := idx(1,1,2);
a2Img[idx(1,1,2)] := idx(1,1,1);
a2 := PermList(a2Img);

s2Img := [1..24];
s2Img[idx(1,1,2)] := idx(1,1,3);
s2Img[idx(1,1,3)] := idx(1,1,2);
s2 := PermList(s2Img);

tImg := [1..24];
tImg[idx(1,1,3)] := idx(1,1,4);
tImg[idx(1,1,4)] := idx(1,1,3);
t := PermList(tImg);

rels := [
  a^2, a1^2, s^2, (a1*s)^3,
  a2^2, s2^2, (a2*s2)^3,
  t^2, (s2*t)^3, Comm(a2,t),
  Comm(a1, a*a1*a^-1), Comm(a1, a*s*a^-1),
  Comm(s, a*a1*a^-1), Comm(s, a*s*a^-1),
  Comm(a2, a*a2*a^-1), Comm(a2, a*s2*a^-1),
  Comm(s2, a*a2*a^-1), Comm(s2, a*s2*a^-1),
  Comm(s,t),
  Comm(t, a*t*a^-1), Comm(t, a1*t*a1^-1)
];

for r in rels do
  Print(r = (), " ");
od;
Print("\n");
Print("order ", Size(Group([a,a1,s,a2,s2,t])), "\n");
QUIT;
