"""The drug-drug interactions an adverse-event resource states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "twosides"


class Twosides(Asset):

    options = AssetOptions(
        name="twosides",
        version="unversioned",
        profile=AssetProfile(
            subject="the drug pairs an adverse-event resource reports as interacting",
            coverage=(
                "one row per reported drug pair and adverse event, with the pair's "
                "signal statistic"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "an adverse-event resource shipped as one delimited table, one row per "
                "drug pair and adverse event"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": ",",
                # The resource states one row per drug pair and adverse event; the
                # graph reads the pair, which the many events repeat, once.
                "qualify": (
                    "ROW_NUMBER() OVER ("
                    "PARTITION BY drug_1_rxnorn_id, drug_2_rxnorm_id"
                    ") = 1"
                ),
            },
            members={"twosides_interactions": "url__TWOSIDES.csv.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the drug pairs the resource reports as interacting, one row per "
                "pair, so a consumer can follow which drugs a resource records "
                "together.",
                limitations=(
                    Limitation(
                        "The resource states each pair once per adverse event with a "
                        "signal statistic; the graph reads the pair and leaves the "
                        "adverse event and the statistic, which the drug interaction "
                        "record does not carry."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one drug pair and adverse event, with each drug's name "
                    "and the pair's signal statistic."
                ),
            ),
        ),
    )
