"""The curated splice-variant asset, read from its sequence container's headers."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "unip_iso"


class UnipIso(Asset):

    options = AssetOptions(
        name="unip_iso",
        version="unversioned",
        profile=AssetProfile(
            subject="splice variants of curated protein entries",
            coverage=(
                "one row per variant record, stating the variant's accession and the "
                "entry it belongs to"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a sequence container, one record per variant whose header names the "
                "variant's accession and the entry"
            ),
        ),
        layout=AssetLayout(
            kind="fasta",
            locator=str(SOURCES),
            format="fasta",
            members={"variant_headers": "url__uniprot_sprot_varsplic.fasta.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read each variant record's header, so a consumer can resolve a "
                "variant's accession onto the entry it belongs to.",
                limitations=(
                    Limitation(
                        "The container states each variant's sequence under its header; "
                        "the graph reads the header and not the sequence."
                    ),
                    Limitation(
                        "The container states variants of every organism; the graph "
                        "reads every header, because an accession identifies one "
                        "sequence whatever the organism."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one variant record and the accession its header states."
                ),
            ),
        ),
    )
