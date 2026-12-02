"""The consensus protein-interaction list of one aggregation resource."""

from pathlib import Path

from ekatlas import (
    Asset, AssetAuthority, AssetLayout, AssetOptions, AssetProfile, Claim,
    Limitation, Meaning, Purpose,
)

SOURCES = Path(__file__).parents[3] / "sources" / "cpdb"


class Cpdb(Asset):

    options = AssetOptions(
        name="cpdb",
        version="35",
        profile=AssetProfile(
            subject="the human protein interactions an aggregation resource lists",
            coverage=(
                "every interaction line, with the databases it rests on, its "
                "publications and the identifiers of the participants it lists"
            ),
            authority=AssetAuthority.DERIVED,
            basis=(
                "an aggregation of several interaction databases, one line per "
                "interaction with the participants' identifiers as packed lists"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The file opens with a free-text comment line before its header.
                "skip": "1",
                "all_varchar": "true",
                # A symbol the file states that is a sentence, a fusion name or a
                # variant label is not a gene symbol; the graph reads the rows whose
                # participants are symbol-shaped.
                "where": (
                    "interaction_participants_genename NOT LIKE '% %' "
                    "AND interaction_participants_genename NOT LIKE '%*%' "
                    "AND interaction_participants_genename NOT LIKE '%/%'"
                ),
            },
            members={"cpdb_pairs": "url__ConsensusPathDB_human_PPI.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the interactions the resource lists, with the databases it "
                "rests on and the packed participant lists, so a consumer can follow "
                "the pairs an aggregate of many sources records.",
                limitations=(
                    Limitation(
                        "The file packs each participant column as a list; the graph "
                        "reads the gene-name column and splits it, and does not read "
                        "the parallel identifier columns."
                    ),
                    Limitation(
                        "The resource aggregates other databases, so a pair here may "
                        "be restated from a database the graph already reads."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one interaction the resource lists, with the "
                    "participants, databases and publications it states."
                ),
            ),
        ),
    )
