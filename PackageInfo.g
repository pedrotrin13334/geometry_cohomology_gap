SetPackageInfo( rec(
  PackageName := "geometry_cohomology_gap",
  Subtitle := "Centralizer cohomology computations for finite and self-similar groups",
  Version := "0.1.0",
  Date := "08/12/2026",
  PackageWWWHome := "https://example.invalid/geometry-cohomology-gap",
  PackageInfoURL := "https://example.invalid/geometry-cohomology-gap/PackageInfo.g",
  README_URL := "https://example.invalid/geometry-cohomology-gap/README.md",
  ArchiveURL := "https://example.invalid/geometry-cohomology-gap/geometry_cohomology_gap-0.1.0.tar.gz",
  ArchiveFormats := ".tar.gz",
  AbstractHTML := "Computes centralizer spectra, extension Fisher profiles, orbital ranks, and colored Schreier data for finite groups and finite level quotients of self-similar groups.",
  Persons := [ rec(
    LastName := "Trindade",
    FirstNames := "Pedro",
    IsAuthor := true,
    IsMaintainer := true,
    Email := "maintainer@geometry-cohomology.invalid",
    WWWHome := "https://example.invalid/geometry-cohomology-gap"
  ) ],
  Description := "Computes centralizer spectra, conjugation-cloud metrics, extension Fisher profiles, orbital data, and colored Schreier data for finite groups and finite level quotients of self-similar groups.",
  License := "GPL-3.0-or-later",
  PackageDoc := rec(
    BookName := "geometry_cohomology_gap",
    ArchiveURLSubset := ["doc"],
    HTMLStart := "doc/chap0.html",
    PDFFile := "doc/manual.pdf",
    SixFile := "doc/manual.six",
    LongTitle := "Centralizer cohomology computations"
  ),
  Dependencies := rec(
    GAP := "4.12",
    NeededOtherPackages := [],
    SuggestedOtherPackages := [ ["FR", ">= 2.4"], ["SmallGrp", ">= 1.4"] ],
    ExternalConditions := []
  ),
  AvailabilityTest := function()
    return true;
  end,
  Autoload := false,
  BannerString := "geometry_cohomology_gap 0.1.0"
) );
