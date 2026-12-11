A := AlternatingGroup(4);;
G := WreathProduct(A, A);;
cls := ConjugacyClasses(G);;
for i in [1 .. Length(cls)] do
  g := Representative(cls[i]);;
  p := ListPerm(g, 16);;
  sigma := [];;
  blocks := [];;
  for b in [0 .. 4 - 1] do
    imgs := p{[b * 4 + 1 .. b * 4 + 4]};;
    Add(sigma, QuoInt(imgs[1] - 1, 4));;
    Add(blocks, List(imgs, x -> (x - 1) mod 4));;
  od;;
  AppendTo("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/A4_g2_classes.tsv", "CLASS\t", String(i), "\t",
           JoinStringsWithSeparator(List(sigma, String), ","), "\t",
           JoinStringsWithSeparator(List(Concatenation(blocks), String),
                                    ","), "\n");;
od;;
QUIT;
