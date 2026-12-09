LoadPackage("smallgrp");;
LoadPackage("geometry_cohomology_gap");;

Run := function( gid, nid, name )
    local G, Ns, N, t0, sp;
    G := SmallGroup( 64, gid );
    Ns := Filtered( NormalSubgroups( G ),
        N -> Size( N ) = 8 and IdGroup( N ) = nid
             and Size( FactorGroup( G, N ) ) = 8
             and IsEmpty( ComplementClassesRepresentatives( G, N ) ) );
    if IsEmpty( Ns ) then
        Print( name, ": no nonsplit normal subgroup\n" );
        return;
    fi;
    N := Ns[1];
    t0 := Runtime();
    sp := SectionProfileC( G, N, 0 );
    Print( name, " group=SmallGroup(64,", gid, ")",
           " kernel=", IdGroup( N ),
           " quotient=", IdGroup( FactorGroup( G, N ) ), "\n" );
    Print( name, " sections=", sp.sectionCount,
           " minDistinct=", sp.minDistinct,
           " minimizing=", sp.minimizingSections,
           " profile=", sp.profile,
           " complete=", sp.complete,
           " cpu_ms=", Runtime() - t0, "\n" );
end;;

Run( 31, [ 8, 4 ], "Q8" );
Run( 97, [ 8, 3 ], "D8" );
QUIT;
