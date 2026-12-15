SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("smallgrp");;

for id in [1..51] do
  Esib := SmallGroup(32, id);
  spectrum := Collected(List(Elements(Esib), x -> Size(Centralizer(Esib, x))));
  Sort(spectrum, function(a, b) return a[1] < b[1]; end);
  Print("SPEC\t", id, "\t",
        JoinStringsWithSeparator(
          List(spectrum, p -> Concatenation(String(p[1]), ":", String(p[2]))), ","),
        "\n");
od;
QUIT;
