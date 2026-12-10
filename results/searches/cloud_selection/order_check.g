LoadPackage("fr");;
trans := [[15,15],[16,16],[14,14],[13,13],[11,9],[12,10],[10,12],[9,11],[7,7],[8,8],[6,6],[5,5],[3,1],[4,2],[2,4],[1,3]];;
outs := [(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
G12 := Group(ActivityPerm(g1, 12), ActivityPerm(g2, 12));;
G13 := Group(ActivityPerm(g1, 13), ActivityPerm(g2, 13));;
Print("size12 ", Size(G12), " size13 ", Size(G13), "\n");
proj := GroupHomomorphismByImagesNC(G13, G12,
  [ActivityPerm(g1,13), ActivityPerm(g2,13)],
  [ActivityPerm(g1,12), ActivityPerm(g2,12)]);;
Print("kernel ", Size(Kernel(proj)), "\n");
QUIT;
