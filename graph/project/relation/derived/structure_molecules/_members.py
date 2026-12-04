"""Project each structure-chain row onto the protein it maps to."""

from ekatlas import (
    STR,
    Definition,
    NullableType,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.pdb_chains.chains import PdbChainRows
from project.relation.source.uniprot_pdb.pairs import UniprotPdbPairs


chains = PdbChainRows.row_source()
pdb_pairs = UniprotPdbPairs.row_source()


class StructureMemberRows(Stage(chains)):
    options = StageOptions(
        name="structure_member_rows",
        definition=Definition(
            grain="one row per structure chain, naming the protein",
            identity=("pdb", "chain", "sp_primary"),
        ),
    )

    pdb = computed_field(chains.shape.pdb, meaning=Omitted)
    chain = computed_field(chains.shape.chain, meaning=Omitted)
    sp_primary = computed_field(chains.shape.sp_primary, meaning=Omitted)
    symbol = computed_field(
        value_expression("UNIPROT:").append(chains.shape.sp_primary.alter_rows().drop_null()),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class UniprotPdbMemberRows(Stage(pdb_pairs)):
    options = StageOptions(
        name="uniprot_pdb_member_rows",
        definition=Definition(
            grain="one row per entry and accession, naming the protein",
            identity=("pdb", "sp_primary"),
        ),
    )

    pdb = computed_field(pdb_pairs.shape.pdb, meaning=Omitted)
    chain = computed_field(
        value_expression(None, logical_type=NullableType(STR)), meaning=Omitted
    )
    sp_primary = computed_field(pdb_pairs.shape.accession, meaning=Omitted)
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            pdb_pairs.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
