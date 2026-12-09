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
    local classes, pairs, sizes, spectrum, c;

    if not IsFinite( G ) then
        Error( "CentralizerSpectrum: G must be finite" );
    fi;

    classes := ConjugacyClasses( G );
    pairs := List( classes, c -> [ Size( G ) / Size( c ), Size( c ) ] );
    sizes := Set( List( pairs, p -> p[ 1 ] ) );
    spectrum := List( sizes,
        c -> [ c, Sum( Filtered( pairs, p -> p[ 1 ] = c ), p -> p[ 2 ] ) ] );
    Sort( spectrum );

    return rec(
        order      := Size( G ),
        classCount := Length( classes ),
        spectrum   := spectrum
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
