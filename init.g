if IsKernelExtensionAvailable( "geometry_cohomology_gap" ) then
    LoadKernelExtension( "geometry_cohomology_gap" );
fi;

if IsKernelExtensionAvailable( "geometry_cohomology_gap", "gibbs_barcode" ) then
    LoadKernelExtension( "geometry_cohomology_gap", "gibbs_barcode" );
fi;

ReadPackage( "geometry_cohomology_gap", "gap/geometry_cohomology_gap.gd" );
