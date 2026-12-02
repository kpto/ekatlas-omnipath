"""The curated microRNA-target asset of one disease resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "mir2dis"


class Mir2Dis(Asset):

    options = AssetOptions(
        name="mir2dis",
        version="unversioned",
        profile=AssetProfile(
            subject="microRNA to target pairs a disease resource curates",
            coverage=(
                "the pairs whose target the file writes as a gene symbol, with the "
                "year and the reference title it states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated resource, one row per microRNA, target and reference, under "
                "a prose line and a header"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # A prose line and a blank line precede the header.
                "skip": "2",
                "all_varchar": "true",
                "strict_mode": "false",
                # A row whose bytes cannot be decoded as utf-8.
                "ignore_errors": "true",
                # The target column holds free text as well as symbols; the graph
                # reads the rows whose target is a symbol.
                "where": "regexp_matches(validated_target, '^[A-Za-z0-9.-]+$')",
            },
            members={"mir2dis_rows": "url_rescued__miR2Disease_miRtar.txt"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the microRNA to target pairs the resource curated, one row per "
                "pair, so a consumer can follow a microRNA to a target it is reported "
                "to act on.",
                limitations=(
                    Limitation(
                        "The target column states a free-text description on some rows, "
                        "such as 'integrin beta(3)'; the graph reads the rows whose "
                        "target is a gene symbol and not those."
                    ),
                    Limitation(
                        "The file states a reference title rather than a publication "
                        "identifier, so the graph carries the title."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one microRNA, target and reference the resource curates."
                ),
            ),
        ),
    )
