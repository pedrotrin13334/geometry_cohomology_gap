
LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;
SetPrintFormattingStatus("*stdout*", false);;
Log2Bits := x -> Log(1.0*x)/Log(2.0);;
ActionDefects := function(E,N)
    local eltsN,posN,pi,Q,perms,q,r,perm,aimg,i;
    eltsN := Elements(N);
    posN := NewDictionary(eltsN,true);
    for i in [1..Length(eltsN)] do AddDictionary(posN,eltsN[i],i); od;
    pi := NaturalHomomorphismByNormalSubgroup(E,N);
    Q := Image(pi);
    perms := [];
    for q in GeneratorsOfGroup(Q) do
        r := PreImagesRepresentative(pi,q);
        perm := PermList(List(eltsN,n -> LookupDictionary(posN,r*n*r^-1)));
        Add(perms,perm);
    od;
    aimg := Group(perms);
    return Log2Bits(Size(aimg));
end;;
Finish := function(name,ord,ord1,ker,k,ia,status)
    Print("MC\t",name,"\t",ord,"\t",ord1,"\t",ker,"\t",k,"\t",ia,"\t",status,"\n");
end;;

Run := function()
    local name,r,p,c,F,G,epi,Q,ord,epi1,Q1,gensQ,imgs,pi,N,ker,ia,k;
    name := "pres_048858"; r := 2; p := 2; c := 3;
    F := FreeGroup(r);
    G := F / [F.1*F.1^-1*F.1^-1*F.1^-1,F.1*F.2^-1*F.2^-1*F.1,F.1^-1*F.1^-1*F.1^-1*F.1^-1];
    epi := EpimorphismPGroup(G,p,c);
    if epi = fail then Finish(name,0,0,0,0,0,"pquot_fail"); return; fi;
    Q := Image(epi); ord := Size(Q);
    if ord < 2 then Finish(name,ord,0,0,0,0,"trivial"); return; fi;
    if ord > 3000 then Finish(name,ord,0,0,0,0,"order_cap"); return; fi;
    epi1 := EpimorphismPGroup(G,p,c-1); Q1 := Image(epi1);
    gensQ := GeneratorsOfGroup(Q);
    imgs := List(gensQ, q -> Image(epi1, PreImagesRepresentative(epi,q)));
    pi := GroupHomomorphismByImagesNC(Q,Q1,gensQ,imgs);
    N := Kernel(pi); ker := Size(N);
    if ker > 300 then Finish(name,ord,Size(Q1),ker,0,0,"kernel_cap"); return; fi;
    ia := ActionDefects(Q,N); k := NrConjugacyClasses(Q);
    Finish(name,ord,Size(Q1),ker,k,ia,"ok");
end;;
Run();;
QUIT;
