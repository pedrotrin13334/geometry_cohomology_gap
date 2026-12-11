#############################################################################
##
##  geometry_cohomology_gap.gi
##
##  Implementations.
##
#############################################################################

#############################################################################
##
##  CentralizerSpectrum( G )
##
InstallGlobalFunction( CentralizerSpectrum, function( G )
    local classes, acc, c, d, key, spec;

    if not IsFinite( G ) then
        Error( "CentralizerSpectrum: G must be finite" );
    fi;

    classes := ConjugacyClasses( G );
    acc := NewDictionary( [], true );
    for c in classes do
        d := Size( G ) / Size( c );
        key := String( d );
        if LookupDictionary( acc, key ) = fail then
            AddDictionary( acc, key, Size( c ) );
        else
            AddDictionary( acc, key, LookupDictionary( acc, key ) + Size( c ) );
        fi;
    od;

    spec := List( Set( List( classes, c -> Size( G ) / Size( c ) ) ),
        d -> [ d, LookupDictionary( acc, String( d ) ) ] );
    Sort( spec );

    return rec(
        order      := Size( G ),
        classCount := Length( classes ),
        spectrum   := spec
    );
end );

#############################################################################
##
##  CloudDistanceMatrix( G )
##
InstallGlobalFunction( CloudDistanceMatrix, function( G )
    local elts, n, csize, pos, i, j;

    if not IsFinite( G ) then
        Error( "CloudDistanceMatrix: G must be finite" );
    fi;

    elts := Elements( G );
    n := Length( elts );
    if n > 20000 then
        Error( "CloudDistanceMatrix: use CentralizerSpectrum for groups of order > 20000" );
    fi;

    csize := List( elts, g -> Size( Centralizer( G, g ) ) );
    pos := NewDictionary( elts, true );
    for i in [ 1 .. n ] do
        AddDictionary( pos, elts[ i ], i );
    od;

    return List( [ 1 .. n ], i -> List( [ 1 .. n ],
        j -> 2 - 2 * csize[ LookupDictionary( pos, elts[ i ]^-1 * elts[ j ] ) ] / n ) );
end );

#############################################################################
##
##  ExtensionProfile( E, N )
##
InstallGlobalFunction( ExtensionProfile, function( E, N )
    local elts, epos, csize, pi, Q, qelts, qpos, nonid, reps, sections,
          best, countBest, profiles, t, s, coc, distinct, prof,
          i, j, p, q1, q2, x, sectionCount;

    if not IsFinite( E ) then
        Error( "ExtensionProfile: E must be finite" );
    fi;
    if not IsNormal( E, N ) then
        Error( "ExtensionProfile: N must be normal in E" );
    fi;

    elts := Elements( E );
    if Length( elts ) > 1000000 then
        Error( "ExtensionProfile: E is too large for the GAP enumerator; use the C kernel" );
    fi;

    epos := NewDictionary( elts, true );
    csize := [];
    for i in [ 1 .. Length( elts ) ] do
        AddDictionary( epos, elts[ i ], i );
        Add( csize, Size( Centralizer( E, elts[ i ] ) ) );
    od;

    pi := NaturalHomomorphismByNormalSubgroup( E, N );
    Q := Image( pi );
    qelts := Elements( Q );
    qpos := NewDictionary( qelts, true );
    for i in [ 1 .. Length( qelts ) ] do
        AddDictionary( qpos, qelts[ i ], i );
    od;

    nonid := Filtered( qelts, q -> q <> One( Q ) );
    reps := List( nonid, q -> Filtered( elts, x -> Image( pi, x ) = q ) );
    sections := List( Cartesian( reps ) );
    sectionCount := Length( sections );
    if sectionCount > 1000000 then
        Error( "ExtensionProfile: too many normalized sections; use the C kernel" );
    fi;

    best := -1;
    countBest := 0;
    profiles := [];

    for t in sections do
        s := List( qelts, q -> One( E ) );
        for i in [ 1 .. Length( nonid ) ] do
            s[ LookupDictionary( qpos, nonid[ i ] ) ] := t[ i ];
        od;

        coc := [];
        for i in [ 1 .. Length( qelts ) ] do
            for j in [ 1 .. Length( qelts ) ] do
                q1 := qelts[ i ];
                q2 := qelts[ j ];
                p := LookupDictionary( qpos, q1 * q2 );
                Add( coc, s[ i ] * s[ j ] * s[ p ]^-1 );
            od;
        od;

        distinct := Length( Set( coc ) );
        prof := Collected( List( coc,
            c -> csize[ LookupDictionary( epos, c ) ] ) );
        Sort( prof );

        if best = -1 or distinct < best then
            best := distinct;
            countBest := 1;
            profiles := [ prof ];
        elif distinct = best then
            countBest := countBest + 1;
            AddSet( profiles, prof );
        fi;
    od;

    return rec(
        totalGroupOrder   := Size( E ),
        kernelOrder       := Size( N ),
        quotientOrder     := Size( Q ),
        sectionCount      := sectionCount,
        minDistinct       := best,
        minimizingSections := countBest,
        profiles          := profiles
    );
end );

#############################################################################
##
##  SelfSimilarLevelQuotient( G, n )
##
InstallGlobalFunction( SelfSimilarLevelQuotient, function( G, n )
    if LoadPackage( "fr" ) <> true then
        Error( "SelfSimilarLevelQuotient: the FR package is required" );
    fi;
    return PcGroup( G, n );
end );

#############################################################################
##
##  GrigorchukLevel( n )
##
InstallGlobalFunction( GrigorchukLevel, function( n )
    if LoadPackage( "fr" ) <> true then
        Error( "GrigorchukLevel: the FR package is required" );
    fi;
    return PcGroup( GrigorchukGroup, n );
end );

#############################################################################
##
##  GrigorchukSpectrum( n )
##
InstallGlobalFunction( GrigorchukSpectrum, function( n )
    return CentralizerSpectrum( GrigorchukLevel( n ) );
end );

#############################################################################
##
##  OrbitalRank( G, X )
##
InstallGlobalFunction( OrbitalRank, function( G, X )
    return Length( OrbitsDomain( G, Tuples( X, 2 ), OnPairs ) );
end );

#############################################################################
##
##  ColoredBettiNumbers( G, X, gens )
##
InstallGlobalFunction( ColoredBettiNumbers, function( G, X, gens )
    local colored, edges, c, i, v, w, e, s;

    colored := [];
    for s in [ 1 .. Length( gens ) ] do
        for v in X do
            w := v^gens[ s ];
            if v <> w then
                e := Set( [ v, w ] );
                AddSet( colored, [ e, s ] );
            fi;
        od;
    od;

    edges := Set( List( colored, e -> e[ 1 ] ) );
    c := Length( Orbits( G, X ) );

    return rec(
        vertexCount      := Length( X ),
        edgeCount        := Length( edges ),
        coloredEdgeCount := Length( colored ),
        components       := c,
        b1               := Length( colored ) - Length( X ) + c
    );
end );

#############################################################################
##
##  TwistPair( E, N )
##
InstallGlobalFunction( TwistPair, function( E, N )
    local pi, Q, eltsN, posN, perms, q, r, perm, aimg, inn, alpha, alphaOut,
          profile, minDistinct, ic, split, sectionCount, i;

    if not IsFinite( E ) then
        Error( "TwistPair: E must be finite" );
    fi;
    if not IsNormal( E, N ) then
        Error( "TwistPair: N must be normal in E" );
    fi;

    eltsN := Elements( N );
    posN := NewDictionary( eltsN, true );
    for i in [ 1 .. Length( eltsN ) ] do
        AddDictionary( posN, eltsN[ i ], i );
    od;

    pi := NaturalHomomorphismByNormalSubgroup( E, N );
    Q := Image( pi );
    perms := [];
    for q in GeneratorsOfGroup( Q ) do
        r := PreImagesRepresentative( pi, q );
        perm := PermList( List( eltsN,
            n -> LookupDictionary( posN, r * n * r^-1 ) ) );
        Add( perms, perm );
    od;
    aimg := Group( perms );
    inn := Group( List( GeneratorsOfGroup( N ),
        n -> PermList( List( eltsN,
            x -> LookupDictionary( posN, n * x * n^-1 ) ) ) ) );

    alpha := Log( 1.0 * Size( aimg ) ) / Log( 2.0 );
    alphaOut := Log( 1.0 * Size( aimg ) / Size( Intersection( aimg, inn ) ) ) / Log( 2.0 );

    sectionCount := Size( N )^( Size( Q ) - 1 );
    if sectionCount <= 1000000 then
        profile := ExtensionProfile( E, N );
        minDistinct := profile.minDistinct;
        ic := Log( 1.0 * minDistinct ) / Log( 2.0 );
        split := ( minDistinct = 1 );
    else
        profile := fail;
        minDistinct := fail;
        ic := fail;
        split := Length( ComplementClassesRepresentatives( E, N ) ) > 0;
        if split then
            ic := 0.0;
        fi;
    fi;

    return rec(
        Ialpha        := alpha,
        IalphaOut     := alphaOut,
        Ic            := ic,
        split         := split,
        minDistinct   := minDistinct,
        profile       := profile
    );
end );

#############################################################################
##
##  OrbitalComplex( G, X )
##
InstallGlobalFunction( OrbitalComplex, function( G, X )
    local n, posX, orbs, pairToOrb, i, j, p, key, classes, reps, sizes,
          orbData, colorsByOrb, rep, seenOrb, orbIndex, u, v, edgeCount, Ecol,
          c, uidx, vidx, orbU, orbV, edgeColors;

    if not IsFinite( G ) then
        Error( "OrbitalComplex: G must be finite" );
    fi;

    n := Length( X );
    posX := NewDictionary( X, true );
    for i in [ 1 .. n ] do
        AddDictionary( posX, X[ i ], i );
    od;

    orbs := OrbitsDomain( G, Tuples( X, 2 ), OnPairs );
    pairToOrb := NewDictionary( [], true );
    for i in [ 1 .. Length( orbs ) ] do
        for p in orbs[ i ] do
            uidx := LookupDictionary( posX, p[ 1 ] );
            vidx := LookupDictionary( posX, p[ 2 ] );
            key := ( uidx - 1 ) * n + vidx;
            AddDictionary( pairToOrb, key, i );
        od;
    od;

    classes := ConjugacyClasses( G );
    reps := List( classes, Representative );
    sizes := List( classes, Size );

    colorsByOrb := List( orbs, i -> [] );
    for i in [ 1 .. Length( classes ) ] do
        rep := reps[ i ];
        c := Size( G ) / sizes[ i ];
        seenOrb := NewDictionary( [], true );
        for u in X do
            v := u^rep;
            key := ( LookupDictionary( posX, u ) - 1 ) * n
                   + LookupDictionary( posX, v );
            orbIndex := LookupDictionary( pairToOrb, key );
            if LookupDictionary( seenOrb, orbIndex ) = fail then
                AddDictionary( seenOrb, orbIndex, true );
                AddSet( colorsByOrb[ orbIndex ], c );
            fi;
        od;
    od;

    orbData := List( [ 1 .. Length( orbs ) ],
        i -> rec( orbital := orbs[ i ], size := Length( orbs[ i ] ),
                  colors := colorsByOrb[ i ] ) );

    edgeCount := 0;
    Ecol := 0;
    for i in [ 1 .. n ] do
        for j in [ i + 1 .. n ] do
            orbU := LookupDictionary( pairToOrb, ( i - 1 ) * n + j );
            orbV := LookupDictionary( pairToOrb, ( j - 1 ) * n + i );
            edgeColors := Union( orbData[ orbU ].colors, orbData[ orbV ].colors );
            if Length( edgeColors ) > 0 then
                edgeCount := edgeCount + 1;
                Ecol := Ecol + Length( edgeColors );
            fi;
        od;
    od;

    c := Length( Orbits( G, X ) );

    return rec(
        orbitals         := orbData,
        edgeCount        := edgeCount,
        coloredEdgeCount := Ecol,
        components       := c,
        b1               := Ecol - n + c
    );
end );

#############################################################################
##
##  ColoredSchreierBarcode( G, X, gens, theta )
##
InstallGlobalFunction( ColoredSchreierBarcode, function( G, X, gens, theta )
    local n, posX, i, k, s, v, w, j, A, B, L, MatExp, rho, tr, p,
          colored, seen, key, e, parent, rank, find, union, births, total,
          entropy, edge, thetaF;

    n := Length( X );
    if n > 64 then
        if IsBound( _GibbsBarcodeC ) then
            return GibbsBarcodeC( G, X, gens, theta );
        fi;
        Error( "ColoredSchreierBarcode: vertex set too large for the GAP matrix exponential; build the kernel extension" );
    fi;
    if Length( gens ) <> Length( theta ) then
        Error( "ColoredSchreierBarcode: theta and gens have different lengths" );
    fi;
    thetaF := List( theta, t -> 1.0 * t );
    if Sum( thetaF ) < 1.0 - 1.0e-9 or Sum( thetaF ) > 1.0 + 1.0e-9
       or not ForAll( thetaF, t -> t > 0.0 ) then
        Error( "ColoredSchreierBarcode: theta must lie in the open simplex" );
    fi;

    posX := NewDictionary( X, true );
    for i in [ 1 .. n ] do
        AddDictionary( posX, X[ i ], i );
    od;

    A := List( gens, s -> NullMat( n, n, 0 ) );
    for k in [ 1 .. Length( gens ) ] do
        for i in [ 1 .. n ] do
            v := X[ i ];
            w := v^gens[ k ];
            j := LookupDictionary( posX, w );
            A[ k ][ j ][ i ] := 1;
        od;
    od;

    B := List( A, a -> a + TransposedMat( a ) );
    L := IdentityMat( n, 0.0 );
    for k in [ 1 .. Length( gens ) ] do
        L := L - 0.5 * thetaF[ k ] * B[ k ];
    od;

    MatExp := function( M, terms )
        local norm, s, Ms, S, P, fact, t;
        norm := Maximum( List( [ 1 .. n ],
            i -> Sum( List( [ 1 .. n ], j -> M[ i ][ j ] * M[ i ][ j ] ) ) ) );
        s := 0;
        if norm > 1.0 then
            s := Int( Ceil( 0.5 * Log( norm ) / Log( 2.0 ) ) );
        fi;
        Ms := M / ( 2.0^s );
        S := IdentityMat( n, 0.0 );
        P := IdentityMat( n, 0.0 );
        fact := 1.0;
        for t in [ 1 .. terms ] do
            P := P * Ms;
            fact := fact * t;
            S := S + P / fact;
        od;
        for t in [ 1 .. s ] do
            S := S * S;
        od;
        return S;
    end;

    rho := MatExp( -L, 20 );
    tr := Sum( DiagonalOfMat( rho ) );
    p := DiagonalOfMat( rho ) / tr;

    colored := [];
    seen := NewDictionary( [], true );
    for k in [ 1 .. Length( gens ) ] do
        for i in [ 1 .. n ] do
            v := X[ i ];
            w := v^gens[ k ];
            j := LookupDictionary( posX, w );
            if i <> j then
                e := [ Minimum( i, j ), Maximum( i, j ) ];
                key := Concatenation( String( e ), ":", String( k ) );
                if LookupDictionary( seen, key ) = fail then
                    AddDictionary( seen, key, true );
                    Add( colored, [ e[ 1 ], e[ 2 ],
                        Maximum( p[ e[ 1 ] ], p[ e[ 2 ] ] ) ] );
                fi;
            fi;
        od;
    od;

    Sort( colored, function( a, b ) return a[ 3 ] < b[ 3 ]; end );

    parent := [ 1 .. n ];
    rank := List( [ 1 .. n ], i -> 0 );
    find := function( x )
        while parent[ x ] <> x do
            x := parent[ x ];
        od;
        return x;
    end;
    union := function( a, b )
        local ra, rb;
        ra := find( a );
        rb := find( b );
        if ra = rb then
            return false;
        fi;
        if rank[ ra ] < rank[ rb ] then
            parent[ ra ] := rb;
        elif rank[ ra ] > rank[ rb ] then
            parent[ rb ] := ra;
        else
            parent[ rb ] := ra;
            rank[ ra ] := rank[ ra ] + 1;
        fi;
        return true;
    end;

    births := [];
    for edge in colored do
        if not union( edge[ 1 ], edge[ 2 ] ) then
            Add( births, edge[ 3 ] );
        fi;
    od;

    total := 0.0 + Sum( List( births, b -> 1.0 - b ) );
    if total = 0.0 then
        entropy := 0.0;
    else
        entropy := -Sum( List( births,
            b -> ( 1.0 - b ) / total * Log( ( 1.0 - b ) / total ) / Log( 2.0 ) ) );
    fi;

    return rec(
        vertexCount      := n,
        coloredEdgeCount := Length( colored ),
        births           := births,
        totalPersistence := total,
        entropy          := entropy
    );
end );

#############################################################################
##
##  ResidualLoss( pi, g )
##
InstallGlobalFunction( ResidualLoss, function( pi, g )
    local Gm, Gn, K, C, coset, r, Dm, Dn, loss, classSize, imageG;

    Gm := Source( pi );
    Gn := Range( pi );
    if not IsFinite( Gm ) then
        Error( "ResidualLoss: the source must be finite" );
    fi;
    if Size( Gm ) > 100000 then
        Error( "ResidualLoss: source too large for the GAP enumerator" );
    fi;

    K := Kernel( pi );
    C := ConjugacyClass( Gm, g );
    coset := RightCoset( K, g );
    r := Length( Intersection( Elements( C ), Elements( coset ) ) );

    classSize := Size( Gm ) / Size( Centralizer( Gm, g ) );
    imageG := Image( pi, g );
    Dm := Log( 1.0 * classSize ) / Log( 2.0 );
    Dn := Log( 1.0 * Size( Gn ) / Size( Centralizer( Gn, imageG ) ) ) / Log( 2.0 );
    loss := Log( 1.0 * r ) / Log( 2.0 );

    return rec(
        Dm            := Dm,
        Dn            := Dn,
        r             := r,
        loss          := loss,
        identityHolds := ( Dm - loss - Dn ) > -1.0e-9
                          and ( Dm - loss - Dn ) < 1.0e-9
    );
end );

#############################################################################
##
##  SectionProfileC( E, N[, limit] )
##
InstallGlobalFunction( SectionProfileC, function( arg )
    local E, N, limit, elts, nE, epos, i, x, classes, c, d, csize,
          distinctSizes, cls, pi, Q, qelts, qpos, qmul, fibers, qi,
          mult, inv, idpos, args, res, profile, filter, t0,
          hist, totalHist, cocycleEntropy;

    t0 := Runtime();
    if Length( arg ) < 2 or Length( arg ) > 3 then
        Error( "usage: SectionProfileC( E, N [, limit] )" );
    fi;
    E := arg[ 1 ];
    N := arg[ 2 ];
    limit := 100000000;
    if Length( arg ) = 3 then
        limit := arg[ 3 ];
    fi;

    if not IsFinite( E ) then
        Error( "SectionProfileC: E must be finite" );
    fi;
    if not IsNormal( E, N ) then
        Error( "SectionProfileC: N must be normal in E" );
    fi;
    if not IsBound( _SectionProfileC ) then
        Error( "SectionProfileC: the kernel extension is not loaded" );
    fi;

    nE := Size( E );
    if nE > 4096 then
        Error( "SectionProfileC: the multiplication table is limited to groups of order 4096" );
    fi;

    elts := Elements( E );
    epos := NewDictionary( elts, true );
    for i in [ 1 .. nE ] do
        AddDictionary( epos, elts[ i ], i );
    od;

    classes := ConjugacyClasses( E );
    csize := [];
    for c in classes do
        d := Size( E ) / Size( c );
        for x in c do
            csize[ LookupDictionary( epos, x ) ] := d;
        od;
    od;
    distinctSizes := Set( csize );
    cls := List( csize, d -> Position( distinctSizes, d ) );

    pi := NaturalHomomorphismByNormalSubgroup( E, N );
    Q := Image( pi );
    qelts := Elements( Q );
    qelts := Concatenation( [ One( Q ) ],
        Filtered( qelts, q -> q <> One( Q ) ) );
    qpos := NewDictionary( qelts, true );
    for i in [ 1 .. Length( qelts ) ] do
        AddDictionary( qpos, qelts[ i ], i );
    od;

    qmul := Concatenation( List( qelts,
        a -> List( qelts, b -> LookupDictionary( qpos, a * b ) ) ) );

    fibers := List( [ 1 .. Length( qelts ) - 1 ], i -> [] );
    for x in elts do
        qi := LookupDictionary( qpos, Image( pi, x ) );
        if qi > 1 then
            Add( fibers[ qi - 1 ], LookupDictionary( epos, x ) );
        fi;
    od;
    filter := Filtered( fibers, f -> Length( f ) = 0 );
    if not IsEmpty( filter ) then
        Error( "SectionProfileC: a fiber over Q is empty" );
    fi;

    mult := Concatenation( List( elts,
        x -> List( elts, y -> LookupDictionary( epos, x * y ) ) ) );
    inv := List( elts, x -> LookupDictionary( epos, x^-1 ) );
    idpos := LookupDictionary( epos, One( E ) );

    args := [ mult, inv, cls, fibers, qmul, idpos, limit,
              nE, Length( qelts ), Length( distinctSizes ), 0 ];
    res := _SectionProfileC( args );
    hist := res.cocycleHistogram;
    totalHist := Sum( hist );
    if totalHist > 0 then
        cocycleEntropy := -Sum( hist,
            h -> ( h / totalHist ) * Log( 1.0 * h / totalHist ) / Log( 2.0 ) );
    else
        cocycleEntropy := 0.0;
    fi;

    profile := Filtered( List( [ 1 .. Length( distinctSizes ) ],
        i -> [ distinctSizes[ i ], res.bestProfile[ i ] ] ),
        p -> p[ 2 ] > 0 );
    Sort( profile );

    return rec(
        totalGroupOrder     := Size( E ),
        kernelOrder         := Size( N ),
        quotientOrder       := Length( qelts ),
        sectionCount        := res.totalSections,
        minDistinct         := res.minDistinct,
        minimizingSections  := res.minimizingSections,
        profiles            := [ profile ],
        profile             := profile,
        sectionsEvaluated   := res.sectionsEvaluated,
        complete            := res.complete,
        cocycleHistogram    := hist,
        cocycleEntropy      := cocycleEntropy,
        cpuMilliseconds     := Runtime() - t0
    );
end );

#############################################################################
##
##  GibbsBarcodeC( G, X, gens, theta )
##
InstallGlobalFunction( GibbsBarcodeC, function( G, X, gens, theta )
    local n, posX, i, s, v, perms, thetaF, args, res;

    if not IsBound( _GibbsBarcodeC ) then
        Error( "GibbsBarcodeC: the kernel extension is not loaded" );
    fi;
    if Length( gens ) <> Length( theta ) then
        Error( "GibbsBarcodeC: theta and gens have different lengths" );
    fi;
    thetaF := List( theta, t -> 1.0 * t );
    if Sum( thetaF ) < 1.0 - 1.0e-9 or Sum( thetaF ) > 1.0 + 1.0e-9
       or not ForAll( thetaF, t -> t > 0.0 ) then
        Error( "GibbsBarcodeC: theta must lie in the open simplex" );
    fi;

    n := Length( X );
    if n > 1024 then
        Error( "GibbsBarcodeC: vertex set larger than 1024" );
    fi;

    posX := NewDictionary( X, true );
    for i in [ 1 .. n ] do
        AddDictionary( posX, X[ i ], i );
    od;

    perms := Concatenation( List( gens,
        s -> List( X, v -> LookupDictionary( posX, v^s ) ) ) );

    args := [ n, perms, thetaF, 20 ];
    res := _GibbsBarcodeC( args );

    return rec(
        vertexCount      := res.vertexCount,
        coloredEdgeCount := res.coloredEdgeCount,
        births           := res.births,
        totalPersistence := res.totalPersistence,
        entropy          := res.entropy
    );
end );

#############################################################################
##
##  ConjugacyLiftProfile( E, N )
##
InstallGlobalFunction( ConjugacyLiftProfile, function( E, N )
    local pi, Q, qclasses, counts, C, rep, e, fiber, cq, gensH, H, orbs;

    if not IsFinite( E ) then
        Error( "ConjugacyLiftProfile: E must be finite" );
    fi;
    if not IsNormal( E, N ) then
        Error( "ConjugacyLiftProfile: N must be normal in E" );
    fi;

    pi := NaturalHomomorphismByNormalSubgroup( E, N );
    Q := Image( pi );
    qclasses := ConjugacyClasses( Q );
    counts := [];

    for C in qclasses do
        rep := Representative( C );
        e := PreImagesRepresentative( pi, rep );
        fiber := List( Elements( N ), n -> e * n );
        cq := Centralizer( Q, rep );
        gensH := Concatenation( GeneratorsOfGroup( N ),
            List( GeneratorsOfGroup( cq ),
                  g -> PreImagesRepresentative( pi, g ) ) );
        H := Subgroup( E, gensH );
        orbs := OrbitsDomain( H, fiber, OnPoints );
        Add( counts, Length( orbs ) );
    od;

    return rec(
        totalGroupOrder     := Size( E ),
        kernelOrder         := Size( N ),
        quotientOrder       := Size( Q ),
        quotientClassCount  := Length( qclasses ),
        classCount          := Sum( counts ),
        liftCounts          := counts
    );
end );

#############################################################################
##
##  NottinghamClassNumber( p, t )
##
InstallGlobalFunction( NottinghamClassNumber, function( p, t )
    if not IsBound( _NottinghamClassNumberC ) then
        Error( "NottinghamClassNumber: the kernel extension is not loaded" );
    fi;
    if not IsInt( p ) or not IsInt( t ) or p < 2 or t < 2 then
        Error( "NottinghamClassNumber: p and t must be integers with p >= 2 and t >= 2" );
    fi;
    return _NottinghamClassNumberC( [ p, t ] );
end );
