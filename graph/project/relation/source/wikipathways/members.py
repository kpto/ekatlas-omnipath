"""The pathway membership rows, as the documents state them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.wikipathways import Wikipathways


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class WikipathwaysMembers(SourceRelation[Wikipathways]):
    options = SourceRelationOptions(
        name="wikipathways_members",
        contract=Contract(
            definition=Definition(
                grain="one row per pathway and gene the documents state",
                identity=("pathway", "member"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the gene membership the documents state, one row per pathway "
                    "and gene, with the pathway's title.",
                    limitations=(
                        Limitation(
                            "A pathway's document states its members as uniform "
                            "resource identifiers; the graph reads the gene-system "
                            "identifiers it names."
                        ),
                    ),
                ),
            ),
        ),
    )

    pathway: Field[str] = field(
        definition=_text(
            "The pathway's identifier.",
            "The row states no pathway.",
        ),
        meaning=Omitted,
    )
    pathway_name: Field[str] = field(
        definition=_text(
            "The pathway's title.",
            "The document states no title.",
        ),
        meaning=Omitted,
    )
    member: Field[str] = field(
        definition=_text(
            "The gene's identifier in the gene system.",
            "The row states no gene.",
        ),
        meaning=Omitted,
    )
