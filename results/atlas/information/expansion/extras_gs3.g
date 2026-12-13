", Iout/Log(Float(Size(E))), "\n");
G2 := Group(PermList([4, 5, 6, 7, 8, 9, 1, 2, 3]), PermList([2, 3, 1, 4, 5, 6, 7, 8, 9]));;
Print("gs3_std\t2\t", Size(G2), "\t", Length(ConjugacyClasses(G2)), "\n");
G3 := Group(PermList([10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 1, 2, 3, 4, 5, 6, 7, 8, 9]), PermList([4, 5, 6, 7, 8, 9, 1, 2, 3, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 19, 22, 23, 24, 25, 26, 27]));;
Print("gs3_std\t3\t", Size(G3), "\t", Length(ConjugacyClasses(G3)), "\n");
QUIT;
