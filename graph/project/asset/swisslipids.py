"""The lipid reference asset of one chemistry resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "swisslipids"


class Swisslipids(Asset):

    options = AssetOptions(
        name="swisslipids",
        version="unversioned",
        profile=AssetProfile(
            subject="the lipids a chemistry resource catalogues and their identifiers",
            coverage=(
                "one row per lipid, with its own identifier, name and the identifiers it "
                "carries in neighbouring systems"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated lipid catalogue, one row per lipid with its cross-references"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "all_varchar": "true",
                # The file's extension does not name its compression and the reader
                # mis-detects it, so it is stated; the structure columns otherwise
                # defeat the sniffer.
                "compression": "gzip",
                "quote": "none",
                "escape": "none",
                "strict_mode": "false",
                "null_padding": "true",
            },
            members={"swisslipids_lipids": "lipids.tsv.gz__file.php"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the lipids the resource catalogues and the identifiers it carries "
                "for them, so a consumer can resolve the resource's own key to the "
                "chemistry systems the graph already holds.",
                limitations=(
                    Limitation(
                        "Most of the resource's lipids carry only an InChI key and no "
                        "database identifier, so most rows supply one cross-reference."
                    ),
                    Limitation(
                        "The resource also states structure, mass and class; the graph "
                        "reads the identifiers and the name and not the structure."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one lipid the resource catalogues, with the identifiers "
                    "it carries."
                ),
            ),
        ),
    )
