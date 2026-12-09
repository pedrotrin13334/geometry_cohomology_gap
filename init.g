if IsKernelExtensionAvailable( "geometry_cohomology_gap" ) then
    LoadKernelExtension( "geometry_cohomology_gap" );
fi;

ReadPackage( "geometry_cohomology_gap", "gap/geometry_cohomology_gap.gd" );
