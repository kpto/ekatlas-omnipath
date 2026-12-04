"""Resolve each structure instance's two chains to the proteins they map to."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.source.pdb_chains.chains import PdbChainRows
from project.relation.source.three_did_ddi.structures import DdiStructures


structures = DdiStructures.row_source()
chains = PdbChainRows.row_source()


first_join = structures.join(
    chains,
    on=lambda instance, chain: (
        instance.pdb.alter_rows()
        .drop_null()
        .append(":")
        .append(instance.chain_a.alter_rows().drop_null()),
        chain.pdb.alter_rows().drop_null().append(":").append(
            chain.chain.alter_rows().drop_null()
        ),
    ),
    how="inner",
)


class DdiFirstRows(Stage(first_join)):
    options = StageOptions(
        name="ddi_first_rows",
        definition=Definition(
            grain="one row per instance and first-chain protein",
            identity=("pdb", "protein_a", "chain_b"),
        ),
    )

    pdb = computed_field(
        first_join.shape.left.extract(lambda instance: instance.pdb), meaning=Omitted
    )
    protein_a = computed_field(
        first_join.shape.right.extract(lambda chain: chain.sp_primary), meaning=Omitted
    )
    chain_b = computed_field(
        first_join.shape.left.extract(lambda instance: instance.chain_b), meaning=Omitted
    )


second_join = DdiFirstRows.row_source().join(
    chains,
    on=lambda row, chain: (
        row.pdb.alter_rows().drop_null().append(":").append(
            row.chain_b.alter_rows().drop_null()
        ),
        chain.pdb.alter_rows().drop_null().append(":").append(
            chain.chain.alter_rows().drop_null()
        ),
    ),
    how="inner",
)


class DdiSecondRows(Stage(second_join)):
    options = StageOptions(
        name="ddi_second_rows",
        definition=Definition(
            grain="one row per instance and both proteins",
            identity=("pdb", "protein_a", "protein_b"),
        ),
    )

    pdb = computed_field(
        second_join.shape.left.extract(lambda row: row.pdb), meaning=Omitted
    )
    protein_a = computed_field(
        second_join.shape.left.extract(lambda row: row.protein_a), meaning=Omitted
    )
    protein_b = computed_field(
        second_join.shape.right.extract(lambda chain: chain.sp_primary), meaning=Omitted
    )
