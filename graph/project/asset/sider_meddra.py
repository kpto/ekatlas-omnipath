"""The controlled vocabulary the side-effect resource writes its terms in."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "sider"


class SiderMeddra(Asset):

    options = AssetOptions(
        name="sider_meddra",
        version="unversioned",
        profile=AssetProfile(
            subject="the controlled vocabulary of medical terms",
            coverage="the preferred terms the side-effect resource's identifiers name",
            authority=AssetAuthority.REFERENCE,
            basis="a vocabulary file, one row per concept and term type",
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                "header": "false",
                # Identifiers stay text so they join the resources that state them.
                "all_varchar": "true",
                # The file states each concept as a low-level term and as a preferred
                # term; the side-effect rows state preferred terms, so the graph
                # publishes those.
                "where": "term_type = 'PT'",
                # Some concepts state several preferred names. The declared rule is
                # the lowest numeric code, which the vocabulary assigns in order and
                # which is stable across releases.
                "qualify": (
                    "row_number() OVER ("
                    "PARTITION BY concept_id ORDER BY CAST(numeric_code AS BIGINT)"
                    ") = 1"
                ),
            },
            members={"meddra_terms": "meddra_tsv__meddra.tsv.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the vocabulary's preferred terms, one row per concept, so a "
                "consumer can read what the identifier a side-effect record carries "
                "actually means.",
                limitations=(
                    Limitation(
                        "The file states 320 concepts with more than one preferred "
                        "name; the graph keeps the one with the lowest numeric code, "
                        "so the other names are not read."
                    ),
                    Limitation(
                        "The file states the term's name and numeric code, not its "
                        "definition or its place in the vocabulary's hierarchy, so the "
                        "record carries no parent."
                    ),
                ),
            ),
            claims=(
                Claim("One row is one concept the vocabulary defines, as a preferred term."),
            ),
        ),
    )
