
LoadPackage("fr");;
out := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/data/branch_probe_raw.tsv", false);;
pairs := [
  ["GrigorchukGroups([1,2,3])", GrigorchukGroups([1,2,3])],
  ["BasilicaGroup", BasilicaGroup],
  ["HanoiGroup(3)", HanoiGroup(3)],
  ["GuptaSidkiGroups(3)", GuptaSidkiGroups(3)],
  ["FabrykowskiGuptaGroups(3)", FabrykowskiGuptaGroups(3)],
  ["GrigorchukGroup(global standard)", GrigorchukGroup]
];;
for pair in pairs do
  if IsBound(pair[2]!.BranchingSubgroup) then
    WriteAll(out, Concatenation(pair[1], "\tavailable\t", String(Index(pair[2], pair[2]!.BranchingSubgroup)), "\t", String(Length(GeneratorsOfGroup(pair[2]!.BranchingSubgroup))), "\n"));
  else
    WriteAll(out, Concatenation(pair[1], "\tabsent\t\t\n"));
  fi;
od;
CloseStream(out);
QUIT;
