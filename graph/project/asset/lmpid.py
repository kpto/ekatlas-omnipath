"""The domain-motif interaction asset of one curated resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "lmpid"


class Lmpid(Asset):

    options = AssetOptions(
        name="lmpid",
        version="unversioned",
        profile=AssetProfile(
            subject="domain-motif interactions between proteins",
            coverage=(
                "one row per record: the bait protein's accession, the motif and its "
                "position, the interacting domain and the prey protein's accession"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource, one XML record per domain-motif interaction with "
                "the motif, its position and the two accessions"
            ),
        ),
        layout=AssetLayout(
            kind="xml",
            locator=str(SOURCES),
            format="xml_attributes",
            properties={
                "element": "RECORD",
                "children": (
                    "bait=Bait_UniProt_ID,"
                    "motif=Motif_Instance,"
                    "position=Sequence_Position,"
                    "domain=Interacting_Domain,"
                    "prey=Prey_UniProt_ID,"
                    "references=References"
                ),
            },
            members={"lmpid_records": "url__LMPID_DATA_pubmed_ref.xml"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the domain-motif interactions the resource curates, one row per "
                "record, with the two proteins' accessions and the motif the interaction "
                "rests on, so a consumer can follow what binds what through a short "
                "linear motif.",
                limitations=(
                    Limitation(
                        "The record states a bait protein, a motif and a prey protein; "
                        "the graph reads the two proteins as the pair and the motif as "
                        "the evidence, not as a direction of action."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One record is one domain-motif interaction between the two proteins "
                    "the accessions name."
                ),
            ),
        ),
    )
