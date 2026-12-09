LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;

# Barcodes of the transitive level actions.
for lev in [ 7, 8, 9, 10 ] do
    P := PermGroup( GrigorchukGroup, lev );
    gens := GeneratorsOfGroup( P );
    pts := [ 1 .. 2^lev ];
    theta := List( [ 1 .. Length( gens ) ], i -> 1.0 / Length( gens ) );
    t0 := Runtime();
    r := GibbsBarcodeC( P, pts, gens, theta );
    Print( "level=", lev, " n=", 2^lev,
           " edges=", r.coloredEdgeCount,
           " births=", Length( r.births ),
           " total=", r.totalPersistence,
           " cpu_ms=", Runtime() - t0, "\n" );
od;

# Barcodes of the non-transitive action on level points and 2-subsets.
EncPair := function( a, b )
    return Minimum( a, b ) * 10000 + Maximum( a, b );
end;;

DecPair := function( v )
    return [ QuoInt( v, 10000 ), RemInt( v, 10000 ) ];
end;;

PairAction := function( lev )
    local P, gens, lvlpts, subs, X, pos, perms, g, k, i, v, a, b, img, perm;
    P := PermGroup( GrigorchukGroup, lev );
    gens := GeneratorsOfGroup( P );
    lvlpts := [ 1 .. 2^lev ];
    subs := List( Combinations( lvlpts, 2 ), p -> EncPair( p[1], p[2] ) );
    X := Concatenation( List( lvlpts, x -> -x ), subs );
    pos := NewDictionary( [], true );
    for i in [ 1 .. Length( X ) ] do
        AddDictionary( pos, X[ i ], i );
    od;
    perms := [];
    for k in [ 1 .. Length( gens ) ] do
        g := gens[ k ];
        perm := [];
        for v in X do
            if v < 0 then
                img := -( (-v)^g );
            else
                a := DecPair( v )[1];
                b := DecPair( v )[2];
                img := EncPair( a^g, b^g );
            fi;
            Add( perm, LookupDictionary( pos, img ) );
        od;
        Add( perms, PermList( perm ) );
    od;
    return rec( X := X, perms := perms );
end;;

for lev in [ 4, 5 ] do
    A := PairAction( lev );
    theta := List( [ 1 .. Length( A.perms ) ],
        i -> 1.0 / Length( A.perms ) );
    t0 := Runtime();
    r := GibbsBarcodeC( Group(()), [ 1 .. Length( A.X ) ], A.perms, theta );
    Print( "pairs level=", lev, " n=", Length( A.X ),
           " edges=", r.coloredEdgeCount,
           " births=", Length( r.births ),
           " total=", r.totalPersistence,
           " entropy=", r.entropy,
           " cpu_ms=", Runtime() - t0, "\n" );
od;

QUIT;
