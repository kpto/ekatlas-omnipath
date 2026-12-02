"""The kinase-substrate rows, as the file states them."""

from ekatlas import (
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.kea import Kea


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class KeaKinaseSubstrates(SourceRelation[Kea]):
    options = SourceRelationOptions(
        name="kea_kinase_substrates",
        contract=Contract(
            definition=Definition(
                grain="one row per kinase, substrate site, publication and database",
                identity=("kinase", "substrate_site", "pmid", "database"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the kinase-substrate rows the resource states, one row per "
                    "pair, site, publication and attributed database.",
                    limitations=(
                        Limitation(
                            "The file states no header; the four fields are fixed by "
                            "their position in the row."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The file states no header, so the four fields are fixed by position.
    kinase: Field[str] = field(
        definition=_text(
            "The kinase's gene symbol, from the first column.",
            "The row states no kinase.",
        ),
        meaning=Omitted,
    )
    substrate_site: Field[str] = field(
        definition=_text(
            "The substrate's symbol and modified residue as one token, from the "
            "second column.",
            "The row states no substrate site.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The publication identifier the row cites, from the third column.",
            "The row cites no publication.",
        ),
        meaning=Omitted,
    )
    database: Field[str] = field(
        definition=_text(
            "The database the resource attributes the row to, from the fourth "
            "column.",
            "The row attributes no database.",
        ),
        meaning=Omitted,
    )
