"""The reported side-effect statistics asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "offsides"


class Offsides(Asset):

    options = AssetOptions(
        name="offsides",
        version="unversioned",
        profile=AssetProfile(
            subject="side effects reported for marketed drugs",
            coverage=(
                "drug and event pairs the resource scores from reported cases, with the "
                "contingency counts and the disproportionality score it computes"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "a resource computed from a spontaneous-reporting system, one row per "
                "drug and event with its statistics"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ",",
                # Identifiers stay text so they join the vocabulary, and the declared
                # scope is the published signal criterion: a score of at least two and
                # at least three reports.
                "all_varchar": "true",
                "where": "TRY_CAST(prr AS DOUBLE) >= 2 AND TRY_CAST(a AS BIGINT) >= 3",
            },
            members={"reported_effects": "url__OFFSIDES.csv.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the drug and event pairs the resource scores, one row per pair "
                "with its counts, so a consumer can read what has been reported about a "
                "drug.",
                limitations=(
                    Limitation(
                        "A row is a disproportionality statistic computed from "
                        "spontaneous reports; it is not a rate, a risk or a causal claim."
                    ),
                    Limitation(
                        "The graph reads the rows that meet the published signal "
                        "criterion and not the whole table, so a pair below it is absent "
                        "rather than negative."
                    ),
                    Limitation(
                        "The resource names drugs by its own identifier and events by a "
                        "numeric vocabulary code; the graph reads the drug's identifier "
                        "and resolves the event through the vocabulary, so a row whose "
                        "event the vocabulary does not publish is not read."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one drug and event pair with the counts and score the "
                    "resource computes."
                ),
            ),
        ),
    )
