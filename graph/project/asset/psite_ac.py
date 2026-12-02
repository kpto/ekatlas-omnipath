"""acetylation sites, as a curated modification resource states them."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "psite_ac"


class AcetylationSiteAsset(Asset):

    options = AssetOptions(
        name="psite_ac",
        version="unversioned",
        profile=AssetProfile(
            subject="acetylation sites on proteins",
            coverage=(
                "the resource's human acetylation sites, one row per protein, residue and "
                "site identifier"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated modification resource, one row per site with a version line "
                "and a header block above the columns"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "skip": "3",
                "all_varchar": "true",
                "where": "lower(organism) = 'human'",
            },
            members={'psite_ac_sites': 'url__Acetylation_site_dataset.gz'},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the acetylation sites the resource states, one row per protein and "
                "residue, so a consumer can read where a protein is reported to be "
                "acetylated.",
                limitations=(
                    Limitation(
                        "The file states no enzyme for a site; the graph reads the site "
                        "as an annotation about the protein and not as a modification "
                        "edge, because a modification edge needs an enzyme."
                    ),
                    Limitation(
                        "The file states sites in several organisms; the graph reads "
                        "the human ones, because a residue position belongs to one "
                        "protein sequence."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one acetylation site: the protein, its accession, the "
                    "modified residue and the site identifier."
                ),
            ),
        ),
    )
