if IsKernelExtensionAvailable( "geometry_cohomology_gap" ) then
    LoadKernelExtension( "geometry_cohomology_gap" );
fi;

if IsKernelExtensionAvailable( "geometry_cohomology_gap", "gibbs_barcode" ) then
    LoadKernelExtension( "geometry_cohomology_gap", "gibbs_barcode" );
fi;

if IsKernelExtensionAvailable( "geometry_cohomology_gap", "nottingham" ) then
    LoadKernelExtension( "geometry_cohomology_gap", "nottingham" );
fi;

ReadPackage( "geometry_cohomology_gap", "gap/geometry_cohomology_gap.gd" );
