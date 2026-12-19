SizeScreen([250,40]);;

Spec := function(which,name)
  if which="b" then
    if name="A" then return [0,"B","A"];
    elif name="B" then return [1,"C","B"];
    else return [1,"A","A"]; fi;
  else
    if name="A" then return [0,"C","B"];
    elif name="B" then return [1,"B","A"];
    else return [0,"B","A"]; fi;
  fi;
end;

GenPerm := function(which,name,n)
  local sp,sw,s0,s1,half,p0,p1,x,w,j,img,res;
  if n=0 then return (); fi;
  sp:=Spec(which,name); sw:=sp[1]; s0:=sp[2]; s1:=sp[3];
  half:=2^(n-1);
  p0:=GenPerm(which,s0,n-1); p1:=GenPerm(which,s1,n-1); res:=[];
  for x in [0,1] do for w in [0..half-1] do
    if x=0 then j:=((w+1)^p0)-1; else j:=((w+1)^p1)-1; fi;
    if sw=1 then img:=(1-x)*half+j+1; else img:=x*half+j+1; fi;
    Add(res,img);
  od; od;
  return PermList(res);
end;

Secs := function(p,n)
  local half,list0,list1,x,w,i,j;
  half:=2^(n-1); list0:=[]; list1:=[];
  for x in [0,1] do for w in [0..half-1] do
    i:=x*half+w+1; j:=(i^p)-1;
    if x=0 then Add(list0,(j mod half)+1); else Add(list1,(j mod half)+1); fi;
  od; od;
  return [PermList(list0),PermList(list1)];
end;

PairPerm := function(p0,p1,n)
  local half,res,w;
  half:=2^(n-1); res:=[];
  for w in [0..half-1] do Add(res,(w+1)^p0); od;
  for w in [0..half-1] do Add(res,half+((w+1)^p1)); od;
  return PermList(res);
end;

L2 := function(x) if x=1 then return 0; else return Log2Int(x); fi; end;

CommSub := function(P,N)
  local p,q,res;
  res:=[];
  for p in GeneratorsOfGroup(P) do for q in GeneratorsOfGroup(N) do
    AddSet(res,Comm(p,q));
  od; od;
  return Group(res);
end;

RunAbel := function(which,n)
  local A,B,C,G,D,wl,nm,i,w,k,ok;
  A:=GenPerm(which,"A",n); B:=GenPerm(which,"B",n); C:=GenPerm(which,"C",n);
  G:=Group(A,B,C); D:=DerivedSubgroup(G);
  Print("A32 ABEL ",which," n=",n," G=",L2(Size(G))," D=",L2(Size(D)),
        " abinv=",AbelianInvariants(G),"\n");
  wl:=[]; nm:=[];
  if which="b" then
    Add(wl,A); Add(nm,"A"); Add(wl,B); Add(nm,"B"); Add(wl,C); Add(nm,"C");
    Add(wl,B*A^-1); Add(nm,"p=BA^-1"); Add(wl,C*A^-1); Add(nm,"q=CA^-1");
    Add(wl,B*C^-1); Add(nm,"hb=BC^-1");
    Add(wl,A*B^-1*A*C^-1); Add(nm,"wb");
    Add(wl,B*(A*B^-1*A*C^-1)*B^-1); Add(nm,"B wb B^-1");
  else
    Add(wl,A); Add(nm,"A"); Add(wl,B); Add(nm,"B"); Add(wl,C); Add(nm,"C");
    Add(wl,C*A^-1); Add(nm,"h=CA^-1"); Add(wl,A*B^-1); Add(nm,"p=AB^-1");
    Add(wl,B*C^-1); Add(nm,"S=BC^-1");
    Add(wl,A*B*C^-2*B*C^-1); Add(nm,"w");
    Add(wl,B*C^-1*(A*B*C^-2*B*C^-1)*C*B^-1); Add(nm,"S w S^-1");
  fi;
  for i in [1..Length(wl)] do
    w:=wl[i];
    if w in D then ok:=0; else ok:=-1;
      for k in [1..8] do if w^k in D then ok:=k; break; fi; od; fi;
    Print("A32   ",nm[i]," inD=",w in D," cosetord=",ok,"\n");
  od;
end;

RunSect := function(which,n)
  local A,B,C,G,D,Dd,Dp,A0,B0,C0,G0,id0,gs,i,sc,s0s,s1s,P,Pd,
        hom,ker,kgs,ks,P0,N0,N,PN,Klog,c,comms,names,j;
  A:=GenPerm(which,"A",n); B:=GenPerm(which,"B",n); C:=GenPerm(which,"C",n);
  G:=Group(A,B,C); D:=DerivedSubgroup(G); Dd:=DerivedSubgroup(D);
  gs:=GeneratorsOfGroup(D); s0s:=[]; s1s:=[];
  for i in [1..Length(gs)] do
    sc:=Secs(gs[i],n); Add(s0s,sc[1]); Add(s1s,sc[2]);
  od;
  P:=Group(s0s); Pd:=DerivedSubgroup(P);
  hom:=GroupHomomorphismByImages(D,P,gs,s0s);
  ker:=Kernel(hom); kgs:=GeneratorsOfGroup(ker); ks:=[];
  for i in [1..Length(kgs)] do sc:=Secs(kgs[i],n); Add(ks,sc[2]); od;
  N:=Group(ks);
  hom:=GroupHomomorphismByImages(D,Group(s1s),gs,s1s);
  ker:=Kernel(hom); kgs:=GeneratorsOfGroup(ker); ks:=[];
  for i in [1..Length(kgs)] do sc:=Secs(kgs[i],n); Add(ks,sc[1]); od;
  N0:=Group(ks);
  PN:=CommSub(P,N); Klog:=L2(Size(Dd))-L2(Size(Pd));
  Print("A32 SECT ",which," n=",n," D=",L2(Size(D))," P=",L2(Size(P)),
        " N=N0? ",N=N0," N=",L2(Size(N))," P'=",L2(Size(Pd)),
        " P'<=N? ",IsSubgroup(N,Pd)," P/N=",AbelianInvariants(P/N),
        " D'=",L2(Size(Dd))," [P,N]=",L2(Size(PN)),
        " D'eq=",Klog=L2(Size(PN)),"\n");
  A0:=GenPerm(which,"A",n-1); B0:=GenPerm(which,"B",n-1);
  C0:=GenPerm(which,"C",n-1); G0:=Group(A0,B0,C0); id0:=One(G0);
  comms:=[Comm(A0,B0),Comm(A0,C0),Comm(B0,C0)];
  names:=["[A,B]","[A,C]","[B,C]"];
  for j in [1..3] do c:=comms[j];
    Print("A32   pair(",names[j],",1)inD=",PairPerm(c,id0,n) in D,
          " (1,",names[j],")inD=",PairPerm(id0,c,n) in D,
          " commInPrevD=",c in DerivedSubgroup(G0),"\n");
  od;
end;

RunClos := function(which,n)
  local A,B,C,G,u,h,K,H,A0,B0,C0,G0,h0,H0,id0,res0,res1,g;
  A:=GenPerm(which,"A",n); B:=GenPerm(which,"B",n); C:=GenPerm(which,"C",n);
  G:=Group(A,B,C);
  if which="b" then h:=B*C^-1; u:=A*B^-1*A*C^-1;
  else h:=C*A^-1; u:=A*B*C^-2*B*C^-1; fi;
  H:=NormalClosure(G,Subgroup(G,[h]));
  K:=NormalClosure(G,Subgroup(G,[u]));
  Print("A32 CLOS ",which," n=",n," H=",L2(Size(H))," K=",L2(Size(K)),
        " HeqK=",H=K," H<=K=",IsSubgroup(K,H)," K<=H=",IsSubgroup(H,K),"\n");
  if n>=5 then
    A0:=GenPerm(which,"A",n-1); B0:=GenPerm(which,"B",n-1);
    C0:=GenPerm(which,"C",n-1); G0:=Group(A0,B0,C0); id0:=One(G0);
    if which="b" then h0:=B0*C0^-1; else h0:=C0*A0^-1; fi;
    H0:=NormalClosure(G0,Subgroup(G0,[h0]));
    res0:=[]; res1:=[];
    for g in GeneratorsOfGroup(H0) do
      Add(res0,PairPerm(g,id0,n) in H);
      Add(res1,PairPerm(id0,g,n) in H);
    od;
    Print("A32   H branch: all(g,1)inH=",ForAll(res0,x->x),
          " all(1,g)inH=",ForAll(res1,x->x),"\n");
  fi;
end;

for which in ["b","cc"] do
  for n in [5,6] do RunAbel(which,n); RunSect(which,n); od;
  for n in [4,5,6] do RunClos(which,n); od;
od;
QUIT;
