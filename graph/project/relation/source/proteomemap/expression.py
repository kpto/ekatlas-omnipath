"""The expression rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.proteomemap import ProteomeMap


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class ProteomeMapExpressionRows(SourceRelation[ProteomeMap]):
    options = SourceRelationOptions(
        name="proteomemap_expression",
        contract=Contract(
            definition=Definition(
                grain="one row per protein, with one column per tissue",
                identity=("accession",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the abundance the resource states for a protein in each tissue, one row per protein and one column per tissue.",
                    limitations=(
                        Limitation("The file states its tissues as columns, so a row carries one claim per column."),
                    ),
                ),
            ),
        ),
    )

    accession: Field[str] = field(
        definition=_text("The protein's accession.", "The row states no accession."),
        meaning=Omitted,
    )
    refseq_accession: Field[str] = field(
        definition=_text("The protein's reference-sequence accession.", "The row states none."),
        meaning=Omitted,
    )
    adult_adrenal: Field[str] = field(
        definition=_text("Adult Adrenal, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_colon: Field[str] = field(
        definition=_text("Adult Colon, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_esophagus: Field[str] = field(
        definition=_text("Adult Esophagus, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_frontal_cortex: Field[str] = field(
        definition=_text("Adult Frontal Cortex, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_gallbladder: Field[str] = field(
        definition=_text("Adult Gallbladder, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_heart: Field[str] = field(
        definition=_text("Adult Heart, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_kidney: Field[str] = field(
        definition=_text("Adult Kidney, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_liver: Field[str] = field(
        definition=_text("Adult Liver, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_lung: Field[str] = field(
        definition=_text("Adult Lung, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_ovary: Field[str] = field(
        definition=_text("Adult Ovary, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_pancreas: Field[str] = field(
        definition=_text("Adult Pancreas, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_prostate: Field[str] = field(
        definition=_text("Adult Prostate, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_rectum: Field[str] = field(
        definition=_text("Adult Rectum, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_retina: Field[str] = field(
        definition=_text("Adult Retina, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_spinal_cord: Field[str] = field(
        definition=_text("Adult Spinal Cord, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_testis: Field[str] = field(
        definition=_text("Adult Testis, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    adult_urinary_bladder: Field[str] = field(
        definition=_text("Adult Urinary Bladder, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    b_cells: Field[str] = field(
        definition=_text("B Cells, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    cd4_cells: Field[str] = field(
        definition=_text("CD4 Cells, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    cd8_cells: Field[str] = field(
        definition=_text("CD8 Cells, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    fetal_brain: Field[str] = field(
        definition=_text("Fetal Brain, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    fetal_gut: Field[str] = field(
        definition=_text("Fetal Gut, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    fetal_heart: Field[str] = field(
        definition=_text("Fetal Heart, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    fetal_liver: Field[str] = field(
        definition=_text("Fetal Liver, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    fetal_ovary: Field[str] = field(
        definition=_text("Fetal Ovary, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    fetal_testis: Field[str] = field(
        definition=_text("Fetal Testis, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    monocytes: Field[str] = field(
        definition=_text("Monocytes, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    nk_cells: Field[str] = field(
        definition=_text("NK Cells, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    placenta: Field[str] = field(
        definition=_text("Placenta, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
    platelets: Field[str] = field(
        definition=_text("Platelets, as the resource states it.", "The row states none."),
        meaning=Omitted,
    )
