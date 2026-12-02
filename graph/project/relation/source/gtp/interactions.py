"""The ligand-target interaction rows, as the file states them."""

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

from project.asset.gtp import Gtp


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class GtpInteractions(SourceRelation[Gtp]):
    options = SourceRelationOptions(
        name="gtp_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand, target, action type and recorded action",
                identity=("ligand_id", "target_uniprot_id", "type", "action"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the interactions the resource records, one row per ligand, "
                    "target, action type and action.",
                    limitations=(
                        Limitation(
                            "A row is the curators' record of an assay's result or of "
                            "the literature; it states no potency the graph reads."
                        ),
                    ),
                ),
            ),
        ),
    )

    ligand_id: Field[str] = field(
        definition=_text(
            "The ligand's resource identifier.",
            "The row states no ligand identifier.",
        ),
        meaning=Omitted,
    )
    ligand: Field[str] = field(
        definition=_text(
            "The ligand's name as the resource writes it.",
            "The row states no ligand name.",
        ),
        meaning=Omitted,
    )
    target_uniprot_id: Field[str] = field(
        definition=_text(
            "The target's accession.",
            "The row states no target accession.",
        ),
        meaning=Omitted,
    )
    target_gene_symbol: Field[str] = field(
        definition=_text(
            "The target's gene symbol.",
            "The row states no gene symbol.",
        ),
        meaning=Omitted,
    )
    type: Field[str] = field(
        definition=_text(
            "The action type the resource records, in its own vocabulary.",
            "The row records no action type.",
        ),
        meaning=Omitted,
    )
    action: Field[str] = field(
        definition=_text(
            "The action the resource records, in its own vocabulary.",
            "The row records no action.",
        ),
        meaning=Omitted,
    )
    approved: Field[str] = field(
        definition=_text(
            "Whether the resource records the ligand as approved.",
            "The row states no approval.",
        ),
        meaning=Omitted,
    )
    target_species: Field[str] = field(
        definition=_text(
            "The species the target is stated for.",
            "The row states no species.",
        ),
        meaning=Omitted,
    )
