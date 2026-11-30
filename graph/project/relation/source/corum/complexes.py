"""The complex rows, as the file states them."""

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

from project.asset.corum import Corum


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CorumComplexes(SourceRelation[Corum]):
    options = SourceRelationOptions(
        name="complexes",
        contract=Contract(
            definition=Definition(
                grain="one row per complex the source states",
                identity=("complexid",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the complexes the resource states, one row per complex, with "
                    "its name, organism, subunits and reference as the file writes "
                    "them.",
                    limitations=(
                        Limitation(
                            "The subunits column is the source's own list; the graph "
                            "does not read membership order or stoichiometry from it."
                        ),
                    ),
                ),
            ),
        ),
    )

    complexid: Field[str] = field(
        definition=_text(
            "The source's own identifier for the complex.",
            "The source states no complex identifier.",
        ),
        meaning=Omitted,
    )
    complexname: Field[str] = field(
        definition=_text(
            "The name the source states for the complex.",
            "The source states no name.",
        ),
        meaning=Omitted,
    )
    organism: Field[str] = field(
        definition=_text(
            "The organism the source states for the complex.",
            "The source states no organism.",
        ),
        meaning=Omitted,
    )
    cell_line: Field[str] = field(
        definition=_text(
            "The cell line the source records for the complex.",
            "The source records no cell line.",
        ),
        meaning=Omitted,
    )
    subunits_uniprot_ids: Field[str] = field(
        definition=_text(
            "The subunits' accessions as the source joins them into one list.",
            "The source lists no subunit accession.",
        ),
        meaning=Omitted,
    )
    subunits_gene_name: Field[str] = field(
        definition=_text(
            "The subunits' gene names as the source joins them into one list.",
            "The source lists no subunit gene name.",
        ),
        meaning=Omitted,
    )
    protein_complex_purification_method: Field[str] = field(
        definition=_text(
            "The purification method the source records.",
            "The source records no method.",
        ),
        meaning=Omitted,
    )
    go_id: Field[str] = field(
        definition=_text(
            "The ontology identifiers the source joins for the complex.",
            "The source states no ontology identifier.",
        ),
        meaning=Omitted,
    )
    go_description: Field[str] = field(
        definition=_text(
            "The ontology descriptions the source joins for the complex.",
            "The source states no description.",
        ),
        meaning=Omitted,
    )
    pubmed_id: Field[str] = field(
        definition=_text(
            "The literature identifier the source states for the complex.",
            "The source gives no reference.",
        ),
        meaning=Omitted,
    )
