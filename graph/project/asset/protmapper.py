"""The normalised enzyme-substrate sites of one text-mining resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "protmapper"


class Protmapper(Asset):

    options = AssetOptions(
        name="protmapper",
        version="unversioned",
        profile=AssetProfile(
            subject="normalised enzyme-substrate modification sites",
            coverage=(
                "one row per enzyme, substrate, residue and position a text-mining "
                "resource normalised onto accessions, with the sources it drew from"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a normalisation resource, one row per modification site with the "
                "enzyme and substrate accessions it resolved"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ",",
                "all_varchar": "true",
                "member": "data/export.csv",
            },
            members={"protmapper_rows": "url_rescued__protmapper-suppl.zip"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the modification sites the resource normalised, one row per "
                "enzyme, substrate, residue and position, so a consumer can follow "
                "which enzyme acts on a protein and at which residue.",
                limitations=(
                    Limitation(
                        "The resource resolves text-mined mentions onto accessions; the "
                        "graph reads the resolved site and not the mention it resolved."
                    ),
                    Limitation(
                        "The resource lists the sources it drew from and a belief; the "
                        "graph reads the site and leaves the sources to the edge key."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one enzyme, substrate, residue and position the "
                    "resource normalised."
                ),
            ),
        ),
    )
