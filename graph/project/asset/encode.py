"""The transcription-factor to microRNA pairs an ENCODE network states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "encode"


class Encode(Asset):

    options = AssetOptions(
        name="encode",
        version="unversioned",
        profile=AssetProfile(
            subject="the transcription-factor to microRNA relations an ENCODE network states",
            coverage=(
                "one line per relation, with the transcription factor, the microRNA "
                "and the order the line writes them"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "an ENCODE-derived regulatory network shipped as one line per pair, "
                "each line naming a factor and a microRNA with a tag that states which "
                "endpoint is written first"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": " ",
                "header": "false",
                "auto_detect": "false",
            },
            members={
                "encode_tf_mirna_rows": "tf-mirna__enets10.TF-miRNA.txt"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the factor to microRNA relations the network states, one row per "
                "relation, so a consumer can follow what a factor targets.",
                limitations=(
                    Limitation(
                        "The file states no header; the three fields are fixed by their "
                        "position on each line."
                    ),
                    Limitation(
                        "The file states the pair with a tag naming the order it writes "
                        "them; it states no direction of effect."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One line is one relation, with the factor, the microRNA and the "
                    "tag that says which is written first."
                ),
            ),
        ),
    )
