"""The protein pair rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.cellphonedb_git import CellphonedbGit


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class CellphonedbGitPairs(SourceRelation[CellphonedbGit]):
    options = SourceRelationOptions(
        name="cellphonedb_git_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per protein ligand and receptor",
                identity=("partner_a", "partner_b", "id_cp_interaction", "source"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein pairs the resource states, one row per pair.",
                    limitations=(Limitation("A row states no affinity."),),
                ),
            ),
        ),
    )

    id_cp_interaction: Field[str] = field(
        definition=_text("The resource's identifier.", "The row states none."), meaning=Omitted
    )
    partner_a: Field[str] = field(
        definition=_text("The first partner's accession.", "The row states none."), meaning=Omitted
    )
    partner_b: Field[str] = field(
        definition=_text("The second partner's accession.", "The row states none."), meaning=Omitted
    )
    source: Field[str] = field(
        definition=_text("The source the row states.", "The row states none."), meaning=Omitted
    )
