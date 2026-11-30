"""The curated matrix interaction asset in the standard exchange format."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "matrixdb"


class MatrixDb(Asset):

    options = AssetOptions(
        name="matrixdb",
        version="unversioned",
        profile=AssetProfile(
            subject="interactions between matrix molecules and their partners",
            coverage=(
                "curated interactions whose participants may be proteins, chemicals or "
                "complexes, each stated with its own identifier system and taxon"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a curated interaction resource in the standard exchange format, one "
                "row per interaction record"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="mitab",
            properties={
                "delimiter": "\t",
                "member": "matrixdb_CORE.tab",
                # The file mixes organisms; the graph reads the rows whose stated
                # taxa are human. A participant whose taxon is absent is read,
                # because chemicals and complexes state none.
                "where": (
                    "(taxid_interactor_a IS NULL OR taxid_interactor_a = '-' OR "
                    "regexp_matches(taxid_interactor_a, '^taxid:9606\\(')) AND "
                    "(taxid_interactor_b IS NULL OR taxid_interactor_b = '-' OR "
                    "regexp_matches(taxid_interactor_b, '^taxid:9606\\('))"
                ),
            },
            members={"matrix_interactions": "url__matrixdb_CORE_4_0.tab.zip"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the interactions a curated matrix resource states, one row per "
                "pair and publication, with each participant's identifiers and taxon.",
                limitations=(
                    Limitation(
                        "The resource covers several organisms and states participants "
                        "from several systems; the graph reads the rows whose stated "
                        "taxa are human or absent, so a pair that names a non-human "
                        "participant is not read."
                    ),
                    Limitation(
                        "A row states a detection method and a publication; the graph "
                        "reads neither into a record, so the pair carries no evidence "
                        "and no reference."
                    ),
                    Limitation(
                        "The file states some rows more than once; the graph reads them "
                        "as stated and its derived relations reduce the repeats."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one pair, detection method and publication the resource "
                    "records."
                ),
            ),
        ),
    )
