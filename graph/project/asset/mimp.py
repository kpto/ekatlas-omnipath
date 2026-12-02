"""The curated phosphorylation-site asset with the kinases it names."""

from pathlib import Path

from ekatlas import (
    Asset,
    AssetAuthority,
    AssetLayout,
    AssetOptions,
    AssetProfile,
    Claim,
    Limitation,
    Meaning,
    Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "mimp"


class Mimp(Asset):

    options = AssetOptions(
        name="mimp",
        version="unversioned",
        profile=AssetProfile(
            subject="phosphorylation sites and the kinases reported for them",
            coverage=(
                "the resource's human sites that name at least one kinase and state "
                "a residue, one row per site with the gene, the kinase, the position "
                "and the residues around it"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a resource that collects sites from several databases, one row per "
                "site with the gene, the kinase names it reports, the position, a "
                "flanking window and the attributed sources"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "all_varchar": "true",
                # Only a row that names a kinase states an enzyme, and the modified
                # residue is the middle character of the flanking window.
                "where": (
                    "kinase <> '' AND position <> '' AND "
                    "regexp_matches(flank, '^.{7}[A-Za-z]')"
                ),
            },
            members={"mimp_sites": "url__phosphorylation_data.tab"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the phosphorylation sites the resource reports with a kinase, "
                "so a consumer can follow which enzymes act on a protein and at which "
                "residue.",
                limitations=(
                    Limitation(
                        "Most of the resource's sites name no kinase; the graph reads "
                        "only the rows that do, because a modification needs an "
                        "enzyme."
                    ),
                    Limitation(
                        "A row may name several kinases, one of which can be a kinase "
                        "group rather than a molecule; the graph reads the names that "
                        "are molecule symbols."
                    ),
                    Limitation(
                        "The modified residue is the middle character of the flanking "
                        "window the row states, not a column of its own."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one phosphorylation site: the gene, the kinases "
                    "reported for it, the position, the flanking window and the "
                    "attributed sources."
                ),
            ),
        ),
    )
