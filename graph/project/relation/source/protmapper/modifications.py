"""The modification rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.protmapper import Protmapper


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ProtmapperRows(SourceRelation[Protmapper]):
    options = SourceRelationOptions(
        name="protmapper_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per normalised modification site",
                identity=(
                    "ctrl_id",
                    "target_up_id",
                    "target_res",
                    "target_pos",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the modification sites the resource normalised, one row per "
                    "enzyme, substrate, residue and position.",
                    limitations=(
                        Limitation(
                            "The resource names the enzyme a control and the substrate "
                            "a target; the graph reads both as the modification's ends."
                        ),
                    ),
                ),
            ),
        ),
    )

    control_id: Field[str] = field(
        name="ctrl_id",
        definition=_text("The enzyme's identifier.", "The row states no enzyme."),
        meaning=Omitted,
    )
    control_gene_name: Field[str] = field(
        name="ctrl_gene_name",
        definition=_text(
            "The enzyme's gene name as the resource resolved it.",
            "The row states no enzyme name.",
        ),
        meaning=Omitted,
    )
    substrate_id: Field[str] = field(
        name="target_up_id",
        definition=_text("The substrate's identifier.", "The row states no substrate."),
        meaning=Omitted,
    )
    substrate_gene_name: Field[str] = field(
        name="target_gene_name",
        definition=_text(
            "The substrate's gene name as the resource resolved it.",
            "The row states no substrate name.",
        ),
        meaning=Omitted,
    )
    residue_type: Field[str] = field(
        name="target_res",
        definition=_text(
            "The modified residue's one-letter code.",
            "The row states no residue.",
        ),
        meaning=Omitted,
    )
    residue_position: Field[str] = field(
        name="target_pos",
        definition=_text(
            "The residue's position on the substrate.",
            "The row states no position.",
        ),
        meaning=Omitted,
    )
    sources: Field[str] = field(
        definition=_text(
            "The sources the resource drew the site from, as a list.",
            "The row states no source.",
        ),
        meaning=Omitted,
    )
    belief: Field[str] = field(
        definition=_text(
            "The confidence the resource assigns the site.",
            "The row states no confidence.",
        ),
        meaning=Omitted,
    )
