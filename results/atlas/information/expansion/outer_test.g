OuterByCentralizer := function(E, hom)
  local N, C, Aord, Inord, NC;
  N := Kernel(hom);
  C := Intersection(E, Centralizer(SymmetricGroup(LargestMovedPoint(E)), N));
  Aord := Size(E)/Size(C);
  NC := Size(Intersection(N, C));
  Inord := Size(N)/NC;
  return Log(Float(Aord/Inord))/Log(2.0);
end;
E := Group(PermList([9, 7, 8, 2, 1, 3, 5, 4, 6]), PermList([6, 4, 5, 2, 1, 3, 8, 7, 9]));;
blocks := [[1,2,3],[4,5,6],[7,8,9]];;
act := function(i, e) return First([1..3], j -> OnSets(blocks[i], e) = blocks[j]); end;;
hom := ActionHomomorphism(E, [1..3], act);;
Print("sibling Iout ", OuterByCentralizer(E, hom), "\n");
E := Group(PermList([4, 5, 6, 7, 8, 9, 1, 2, 3]), PermList([2, 3, 1, 4, 5, 6, 7, 8, 9]));;
hom := ActionHomomorphism(E, [1..3], act);;
Print("gs3 Iout ", OuterByCentralizer(E, hom), "\n");
QUIT;
