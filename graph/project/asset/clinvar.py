"""The variant-to-condition asset."""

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

SOURCES = Path(__file__).parents[3] / "sources" / "clinvar"


class ClinVar(Asset):

    options = AssetOptions(
        name="clinvar",
        version="unversioned",
        profile=AssetProfile(
            subject="variants and the conditions they are classified against",
            coverage=(
                "human variants a public archive classifies, with the gene, the "
                "clinical significance and the condition identifiers it states"
            ),
            authority=AssetAuthority.PRIMARY,
            basis=(
                "a public archive, one row per variant, with its classification and "
                "the conditions it names"
            ),
        ),
        layout=AssetLayout(
            kind="csv",
            locator=str(SOURCES),
            format="headered-text",
            properties={
                "delimiter": "\t",
                # The archive states 9.36 million variant rows across every
                # classification; the graph reads the rows it classifies as
                # pathogenic or benign (one flag), that name a gene, and that state a
                # disease-ontology identifier for the condition.
                "where": (
                    "clinsigsimple = '1' AND genesymbol <> '' AND "
                    "phenotypeids LIKE '%MONDO:%'"
                ),
            },
            members={"variants": "url__variant_summary.txt.gz"},
        ),
        meaning=Meaning(
            purpose=Purpose(
                "Read the variant classifications a public archive states, one row per "
                "variant, so a consumer can read which conditions a gene's variants are "
                "classified against.",
                limitations=(
                    Limitation(
                        "The graph reads the rows the archive classifies as pathogenic or "
                        "benign and that state a disease-ontology identifier; a variant "
                        "outside that scope is not read."
                    ),
                    Limitation(
                        "A row states several identifiers for a condition; the graph "
                        "reads the first disease-ontology identifier it finds and the "
                        "other systems are not carried."
                    ),
                ),
            ),
            claims=(
                Claim(
                    "One row is one variant, its gene, its classification and the "
                    "conditions it names."
                ),
            ),
        ),
    )
