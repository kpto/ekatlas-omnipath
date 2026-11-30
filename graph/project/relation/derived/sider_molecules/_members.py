"""Project each side-effect row onto the drug it is about."""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.source.sider.side_effects import SiderSideEffects


rows = SiderSideEffects.row_source()


class SiderDrugRows(Stage(rows)):
    options = StageOptions(
        name="sider_drug_rows",
        definition=Definition(
            grain="one row per side-effect row, naming the drug",
            identity=("drug_key",),
        ),
    )

    drug_key = computed_field(
        rows.shape.stitch_flat.alter_rows().drop_null(),
        meaning=Omitted,
    )
    # The graph keys PubChem compounds as PUBCHEM:CID:<number>; the resource
    # states the same identifier as one token, so the prefix is split out.
    symbol = computed_field(
        value_expression("PUBCHEM:CID:")
        .append(
            rows.shape.stitch_flat.alter_rows()
            .drop_null()
            .replace("CID", "")
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("PUBCHEM"), meaning=Omitted)
