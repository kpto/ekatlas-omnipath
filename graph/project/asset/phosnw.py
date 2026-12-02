"""The kinase-substrate site asset of one high-resolution network resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "phosnw"


class Phosnw(Asset):

    options = AssetOptions(
        name="phosnw",
        version="unversioned",
        profile=AssetProfile(
            subject="kinase-substrate sites a phosphorylation network resource states",
            coverage=(
                "one row per peptide, site and kinase, under the substrate the "
                "resource groups it beneath"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a phosphorylation network, one substrate header followed by the "
                "peptides, sites and kinases it states for that substrate"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="fasta_records",
            properties={"marker": ">", "delimiter": "\t"},
            members={"phosnw_rows": "url__highResolutionNetwork.csv"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the kinase-substrate sites the resource states, one row per "
                "peptide, site and kinase, with the substrate the resource groups it "
                "under, so a consumer can follow which kinases act on a protein and at "
                "which residue.",
                limitations=(
                    Limitation(
                        "The resource groups the rows under a substrate header; the graph "
                        "reads the header as the substrate and not the peptide sequence."
                    ),
                    Limitation(
                        "A row states a score for the site; the graph reads the kinase, "
                        "the substrate and the residue and not the score."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one kinase, substrate and residue the resource states."
                ),
            ),
        ),
    )
