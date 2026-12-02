"""The protein and tissue abundances, one row per pair."""

from typing import cast

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, Selection, Shape,
    Stage, StageOptions, computed_field, value_expression,
)
from ekatlas.distribution.languages.data import RowSource

from project.relation.source.proteomemap.expression import ProteomeMapExpressionRows


rows = ProteomeMapExpressionRows.row_source()


class Tissue00(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_adrenal_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_adrenal"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Adrenal"), meaning=Omitted)
    value = computed_field(rows.shape.adult_adrenal.alter_rows().drop_null(), meaning=Omitted)


class Tissue01(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_colon_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_colon"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Colon"), meaning=Omitted)
    value = computed_field(rows.shape.adult_colon.alter_rows().drop_null(), meaning=Omitted)


class Tissue02(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_esophagus_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_esophagus"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Esophagus"), meaning=Omitted)
    value = computed_field(rows.shape.adult_esophagus.alter_rows().drop_null(), meaning=Omitted)


class Tissue03(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_frontal_cortex_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_frontal_cortex"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Frontal Cortex"), meaning=Omitted)
    value = computed_field(rows.shape.adult_frontal_cortex.alter_rows().drop_null(), meaning=Omitted)


class Tissue04(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_gallbladder_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_gallbladder"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Gallbladder"), meaning=Omitted)
    value = computed_field(rows.shape.adult_gallbladder.alter_rows().drop_null(), meaning=Omitted)


class Tissue05(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_heart_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_heart"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Heart"), meaning=Omitted)
    value = computed_field(rows.shape.adult_heart.alter_rows().drop_null(), meaning=Omitted)


class Tissue06(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_kidney_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_kidney"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Kidney"), meaning=Omitted)
    value = computed_field(rows.shape.adult_kidney.alter_rows().drop_null(), meaning=Omitted)


class Tissue07(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_liver_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_liver"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Liver"), meaning=Omitted)
    value = computed_field(rows.shape.adult_liver.alter_rows().drop_null(), meaning=Omitted)


class Tissue08(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_lung_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_lung"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Lung"), meaning=Omitted)
    value = computed_field(rows.shape.adult_lung.alter_rows().drop_null(), meaning=Omitted)


class Tissue09(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_ovary_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_ovary"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Ovary"), meaning=Omitted)
    value = computed_field(rows.shape.adult_ovary.alter_rows().drop_null(), meaning=Omitted)


class Tissue10(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_pancreas_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_pancreas"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Pancreas"), meaning=Omitted)
    value = computed_field(rows.shape.adult_pancreas.alter_rows().drop_null(), meaning=Omitted)


class Tissue11(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_prostate_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_prostate"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Prostate"), meaning=Omitted)
    value = computed_field(rows.shape.adult_prostate.alter_rows().drop_null(), meaning=Omitted)


class Tissue12(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_rectum_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_rectum"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Rectum"), meaning=Omitted)
    value = computed_field(rows.shape.adult_rectum.alter_rows().drop_null(), meaning=Omitted)


class Tissue13(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_retina_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_retina"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Retina"), meaning=Omitted)
    value = computed_field(rows.shape.adult_retina.alter_rows().drop_null(), meaning=Omitted)


class Tissue14(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_spinal_cord_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_spinal_cord"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Spinal Cord"), meaning=Omitted)
    value = computed_field(rows.shape.adult_spinal_cord.alter_rows().drop_null(), meaning=Omitted)


class Tissue15(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_testis_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_testis"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Testis"), meaning=Omitted)
    value = computed_field(rows.shape.adult_testis.alter_rows().drop_null(), meaning=Omitted)


class Tissue16(Stage(rows)):
    options = StageOptions(
        name="proteomemap_adult_urinary_bladder_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::adult_urinary_bladder"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Adult Urinary Bladder"), meaning=Omitted)
    value = computed_field(rows.shape.adult_urinary_bladder.alter_rows().drop_null(), meaning=Omitted)


class Tissue17(Stage(rows)):
    options = StageOptions(
        name="proteomemap_b_cells_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::b_cells"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("B Cells"), meaning=Omitted)
    value = computed_field(rows.shape.b_cells.alter_rows().drop_null(), meaning=Omitted)


class Tissue18(Stage(rows)):
    options = StageOptions(
        name="proteomemap_cd4_cells_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::cd4_cells"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("CD4 Cells"), meaning=Omitted)
    value = computed_field(rows.shape.cd4_cells.alter_rows().drop_null(), meaning=Omitted)


class Tissue19(Stage(rows)):
    options = StageOptions(
        name="proteomemap_cd8_cells_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::cd8_cells"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("CD8 Cells"), meaning=Omitted)
    value = computed_field(rows.shape.cd8_cells.alter_rows().drop_null(), meaning=Omitted)


class Tissue20(Stage(rows)):
    options = StageOptions(
        name="proteomemap_fetal_brain_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::fetal_brain"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Fetal Brain"), meaning=Omitted)
    value = computed_field(rows.shape.fetal_brain.alter_rows().drop_null(), meaning=Omitted)


class Tissue21(Stage(rows)):
    options = StageOptions(
        name="proteomemap_fetal_gut_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::fetal_gut"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Fetal Gut"), meaning=Omitted)
    value = computed_field(rows.shape.fetal_gut.alter_rows().drop_null(), meaning=Omitted)


class Tissue22(Stage(rows)):
    options = StageOptions(
        name="proteomemap_fetal_heart_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::fetal_heart"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Fetal Heart"), meaning=Omitted)
    value = computed_field(rows.shape.fetal_heart.alter_rows().drop_null(), meaning=Omitted)


class Tissue23(Stage(rows)):
    options = StageOptions(
        name="proteomemap_fetal_liver_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::fetal_liver"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Fetal Liver"), meaning=Omitted)
    value = computed_field(rows.shape.fetal_liver.alter_rows().drop_null(), meaning=Omitted)


class Tissue24(Stage(rows)):
    options = StageOptions(
        name="proteomemap_fetal_ovary_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::fetal_ovary"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Fetal Ovary"), meaning=Omitted)
    value = computed_field(rows.shape.fetal_ovary.alter_rows().drop_null(), meaning=Omitted)


class Tissue25(Stage(rows)):
    options = StageOptions(
        name="proteomemap_fetal_testis_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::fetal_testis"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Fetal Testis"), meaning=Omitted)
    value = computed_field(rows.shape.fetal_testis.alter_rows().drop_null(), meaning=Omitted)


class Tissue26(Stage(rows)):
    options = StageOptions(
        name="proteomemap_monocytes_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::monocytes"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Monocytes"), meaning=Omitted)
    value = computed_field(rows.shape.monocytes.alter_rows().drop_null(), meaning=Omitted)


class Tissue27(Stage(rows)):
    options = StageOptions(
        name="proteomemap_nk_cells_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::nk_cells"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("NK Cells"), meaning=Omitted)
    value = computed_field(rows.shape.nk_cells.alter_rows().drop_null(), meaning=Omitted)


class Tissue28(Stage(rows)):
    options = StageOptions(
        name="proteomemap_placenta_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::placenta"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Placenta"), meaning=Omitted)
    value = computed_field(rows.shape.placenta.alter_rows().drop_null(), meaning=Omitted)


class Tissue29(Stage(rows)):
    options = StageOptions(
        name="proteomemap_platelets_rows",
        definition=Definition(grain="one row per protein and tissue", identity=("claim_key",)),
    )

    claim_key = computed_field(
        rows.shape.accession.alter_rows().drop_null().append("::platelets"),
        meaning=Omitted,
    )
    accession = computed_field(rows.shape.accession.alter_rows().drop_null(), meaning=Omitted)
    tissue = computed_field(value_expression("Platelets"), meaning=Omitted)
    value = computed_field(rows.shape.platelets.alter_rows().drop_null(), meaning=Omitted)


class ExpressionKey(Shape):
    claim_key: Selection[str]
    accession: Selection[str]
    tissue: Selection[str]
    value: Selection[str]


sides = (
    Tissue00.row_source()
    .union(cast(RowSource[Tissue00], Tissue01.row_source()))
    .union(cast(RowSource[Tissue00], Tissue02.row_source()))
    .union(cast(RowSource[Tissue00], Tissue03.row_source()))
    .union(cast(RowSource[Tissue00], Tissue04.row_source()))
    .union(cast(RowSource[Tissue00], Tissue05.row_source()))
    .union(cast(RowSource[Tissue00], Tissue06.row_source()))
    .union(cast(RowSource[Tissue00], Tissue07.row_source()))
    .union(cast(RowSource[Tissue00], Tissue08.row_source()))
    .union(cast(RowSource[Tissue00], Tissue09.row_source()))
    .union(cast(RowSource[Tissue00], Tissue10.row_source()))
    .union(cast(RowSource[Tissue00], Tissue11.row_source()))
    .union(cast(RowSource[Tissue00], Tissue12.row_source()))
    .union(cast(RowSource[Tissue00], Tissue13.row_source()))
    .union(cast(RowSource[Tissue00], Tissue14.row_source()))
    .union(cast(RowSource[Tissue00], Tissue15.row_source()))
    .union(cast(RowSource[Tissue00], Tissue16.row_source()))
    .union(cast(RowSource[Tissue00], Tissue17.row_source()))
    .union(cast(RowSource[Tissue00], Tissue18.row_source()))
    .union(cast(RowSource[Tissue00], Tissue19.row_source()))
    .union(cast(RowSource[Tissue00], Tissue20.row_source()))
    .union(cast(RowSource[Tissue00], Tissue21.row_source()))
    .union(cast(RowSource[Tissue00], Tissue22.row_source()))
    .union(cast(RowSource[Tissue00], Tissue23.row_source()))
    .union(cast(RowSource[Tissue00], Tissue24.row_source()))
    .union(cast(RowSource[Tissue00], Tissue25.row_source()))
    .union(cast(RowSource[Tissue00], Tissue26.row_source()))
    .union(cast(RowSource[Tissue00], Tissue27.row_source()))
    .union(cast(RowSource[Tissue00], Tissue28.row_source()))
    .union(cast(RowSource[Tissue00], Tissue29.row_source()))
)

measured = sides.where(lambda row: row.value.equals("").not_())

claims = measured.group_by(
    keys=ExpressionKey,
    by=lambda row: {
        "claim_key": row.claim_key,
        "accession": row.accession,
        "tissue": row.tissue,
        "value": row.value,
    },
)

claim_key = claims.shape.by


class ProteomeMapAbundances(DerivedRelation(claims)):
    options = DerivedRelationOptions(
        name="proteomemap_abundances",
        contract=Contract(
            definition=Definition(
                grain="one row per protein and tissue the resource states",
                identity=("accession", "tissue"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the abundance the resource states for a protein in a tissue, one row per pair, so a consumer can follow from a protein to where it is abundant.",
                    limitations=(
                        Limitation("A row states the resource's own measurement and no unit."),
                        Limitation("A protein and tissue the resource leaves blank supplies no row."),
                    ),
                ),
                claims=(Claim("One row is one protein and the abundance the resource states for it in one tissue."),),
            ),
        ),
    )

    accession = computed_field(
        claim_key.extract(lambda key: key.accession),
        definition=FieldDefinition("The protein's accession."),
        meaning=Omitted,
    )
    tissue = computed_field(
        claim_key.extract(lambda key: key.tissue),
        definition=FieldDefinition("The tissue the resource measured."),
        meaning=Omitted,
    )
    value = computed_field(
        claim_key.extract(lambda key: key.value),
        definition=FieldDefinition("The abundance the resource states."),
        meaning=Omitted,
    )
