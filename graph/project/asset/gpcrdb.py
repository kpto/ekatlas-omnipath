"""The receptor family a G-protein-coupled receptor resource states."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "gpcrdb"


class Gpcrdb(Asset):

    options = AssetOptions(
        name="gpcrdb",
        version="unversioned",
        profile=AssetProfile(
            subject="the receptor family a G-protein-coupled receptor resource states",
            coverage=(
                "one row per receptor, with the family it belongs to, its name, its "
                "gene symbol, its identifier in the gene system and its accession"
            ),
            authority=AssetAuthority.REFERENCE,
            basis=(
                "a receptor resource shipped as one indented listing whose leaf lines "
                "are quoted records and whose branch lines are family names"
            ),
        ),
        layout=AssetLayout(
            kind="listing",
            locator=str(SOURCES),
            format="quoted_records",
            properties={
                # The leaf records are quoted comma-separated fields; the declared
                # columns read the field positions the resource states them at.
                "fields": (
                    "family_id=1,family=2,receptor=4,entrez=9,symbol=10,uniprot=15"
                ),
                # The record carries the human, mouse and rat parts; the graph reads
                # the receptors that state a human accession.
                "where": "uniprot <> ''",
            },
            members={
                "gpcrdb_receptors": "families__proteins_and_families.txt"
            },
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the receptors the resource classifies, one row per receptor "
                "with the family it belongs to, so a consumer can follow a receptor "
                "to the family a resource places it in.",
                limitations=(
                    Limitation(
                        "The resource states a receptor's human, mouse and rat parts "
                        "on one record; the graph reads the human part and leaves the "
                        "mouse and rat fields."
                    ),
                    Limitation(
                        "The family is the resource's own class and is carried as the "
                        "annotation's value, not resolved onto a vocabulary."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one receptor, with its family, name, symbol, gene "
                    "identifier and accession."
                ),
            ),
        ),
    )
