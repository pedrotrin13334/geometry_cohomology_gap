A := AlternatingGroup(5);;
G := WreathProduct(A, A);;
cls := ConjugacyClasses(G);;
for i in [1 .. Length(cls)] do
  g := Representative(cls[i]);;
  p := ListPerm(g, 25);;
  sigma := [];;
  blocks := [];;
  for b in [0 .. 5 - 1] do
    imgs := p{[b * 5 + 1 .. b * 5 + 5]};;
    Add(sigma, QuoInt(imgs[1] - 1, 5));;
    Add(blocks, List(imgs, x -> (x - 1) mod 5));;
  od;;
  AppendTo("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/A5_g2_classes.tsv", "CLASS\t", String(i), "\t",
           JoinStringsWithSeparator(List(sigma, String), ","), "\t",
           JoinStringsWithSeparator(List(Concatenation(blocks), String),
                                    ","), "\n");;
od;;
QUIT;
