# Search for block-preserving generators that still generate A_m.
#
# The generators are products of disjoint cycles with bounded length:
#
#   x = product of 3-cycles on a triple block system,
#   y = product of transpositions on a pair block system.
#
# The two block systems are either aligned, shifted, or random.  The
# question is whether any such pair generates the full alternating
# group, and whether the generated group stays bounded.

Print("# block-preserving generator search\n");

for m in [12, 24, 48] do
  A := AlternatingGroup(m);

  # x: aligned triple blocks.
  x3 := ();
  for i in [0..m/3-1] do
    x3 := x3 * (3*i+1, 3*i+2, 3*i+3);
  od;

  # y: aligned pair blocks.
  y2 := ();
  for i in [0..m/2-1] do
    y2 := y2 * (2*i+1, 2*i+2);
  od;

  # y: shifted pair blocks, (2,3)(4,5)...(m,1).
  ys := ();
  for i in [0..m/2-1] do
    a := 2*i+2;
    b := 2*i+3;
    if b > m then
      b := 1;
    fi;
    ys := ys * (a,b);
  od;

  for pair in [[y2, "aligned"], [ys, "shifted"]] do
    H := Group(x3, pair[1]);
    Print("M\t", m, "\t", pair[2],
          "\tORDER\t", Size(H),
          "\tAM\t", Size(A),
          "\tEQ\t", Size(H) = Size(A),
          "\n");
  od;

  # Random block systems, with full-length permutation lists so that
  # the degree is always m.
  for trial in [1..4] do
    p := ListPerm(Random(SymmetricGroup(m)), m);
    yr := ();
    for i in [1,3..m-1] do
      yr := yr * (p[i], p[i+1]);
    od;
    q := ListPerm(Random(SymmetricGroup(m)), m);
    xr := ();
    for i in [1,4..m-2] do
      xr := xr * (q[i], q[i+1], q[i+2]);
    od;
    H := Group(xr, yr);
    Print("M\t", m, "\trandom\t", trial,
          "\tORDER\t", Size(H),
          "\tAM\t", Size(A),
          "\tEQ\t", Size(H) = Size(A),
          "\n");
  od;
od;

QUIT;
