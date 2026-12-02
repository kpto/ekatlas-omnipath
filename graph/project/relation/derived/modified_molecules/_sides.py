"""Project each modification row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.derived.kea_modifications.relation import KeaModifications
from project.relation.derived.mimp_modifications.relation import MimpModifications
from project.relation.derived.protmapper_modifications.relation import (
    ProtmapperModifications,
)
from project.relation.source.psite_kin.kinase_substrates import (
    PsiteKinaseSubstratesRows,
)


modifications = PsiteKinaseSubstratesRows.row_source()
kea = KeaModifications.row_source()
sites = MimpModifications.row_source()
normalised = ProtmapperModifications.row_source()


class EnzymeSideRows(Stage(modifications)):
    options = StageOptions(
        name="enzyme_side_rows",
        definition=Definition(
            grain="one row per modification, naming the enzyme",
            identity=("modification_key",),
        ),
    )

    modification_key = computed_field(
        modifications.shape.kin_acc_id.alter_rows()
        .drop_null()
        .append("::")
        .append(modifications.shape.sub_acc_id.alter_rows().drop_null())
        .append("::")
        .append(modifications.shape.sub_mod_rsd.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            modifications.shape.kin_acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class SubstrateSideRows(Stage(modifications)):
    options = StageOptions(
        name="substrate_side_rows",
        definition=Definition(
            grain="one row per modification, naming the substrate",
            identity=("modification_key",),
        ),
    )

    modification_key = computed_field(
        modifications.shape.kin_acc_id.alter_rows()
        .drop_null()
        .append("::")
        .append(modifications.shape.sub_acc_id.alter_rows().drop_null())
        .append("::")
        .append(modifications.shape.sub_mod_rsd.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            modifications.shape.sub_acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class KeaEnzymeSideRows(Stage(kea)):
    options = StageOptions(
        name="kea_enzyme_side_rows",
        definition=Definition(
            grain="one row per modification, naming the enzyme",
            identity=("modification_key",),
        ),
    )

    modification_key = computed_field(
        kea.shape.enzyme_key.append("::")
        .append(kea.shape.substrate_key)
        .append("::")
        .append(kea.shape.residue),
        meaning=Omitted,
    )
    symbol = computed_field(kea.shape.enzyme_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class KeaSubstrateSideRows(Stage(kea)):
    options = StageOptions(
        name="kea_substrate_side_rows",
        definition=Definition(
            grain="one row per modification, naming the substrate",
            identity=("modification_key",),
        ),
    )

    modification_key = computed_field(
        kea.shape.enzyme_key.append("::")
        .append(kea.shape.substrate_key)
        .append("::")
        .append(kea.shape.residue),
        meaning=Omitted,
    )
    symbol = computed_field(kea.shape.substrate_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class MimpEnzymeSideRows(Stage(sites)):
    options = StageOptions(
        name="mimp_enzyme_side_rows",
        definition=Definition(
            grain="one row per modification, naming the enzyme",
            identity=("modification_key",),
        ),
    )

    modification_key = computed_field(
        sites.shape.enzyme_key.append("::")
        .append(sites.shape.substrate_key)
        .append("::")
        .append(sites.shape.residue),
        meaning=Omitted,
    )
    symbol = computed_field(sites.shape.enzyme_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class MimpSubstrateSideRows(Stage(sites)):
    options = StageOptions(
        name="mimp_substrate_side_rows",
        definition=Definition(
            grain="one row per modification, naming the substrate",
            identity=("modification_key",),
        ),
    )

    modification_key = computed_field(
        sites.shape.enzyme_key.append("::")
        .append(sites.shape.substrate_key)
        .append("::")
        .append(sites.shape.residue),
        meaning=Omitted,
    )
    symbol = computed_field(sites.shape.substrate_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class ProtmapperEnzymeSideRows(Stage(normalised)):
    options = StageOptions(
        name="protmapper_enzyme_side_rows",
        definition=Definition(
            grain="one row per modification, naming the enzyme",
            identity=("modification_key",),
        ),
    )

    modification_key = computed_field(
        normalised.shape.enzyme_key.append("::")
        .append(normalised.shape.substrate_key)
        .append("::")
        .append(normalised.shape.residue),
        meaning=Omitted,
    )
    symbol = computed_field(normalised.shape.enzyme_key, meaning=Omitted)
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class ProtmapperSubstrateSideRows(Stage(normalised)):
    options = StageOptions(
        name="protmapper_substrate_side_rows",
        definition=Definition(
            grain="one row per modification, naming the substrate",
            identity=("modification_key",),
        ),
    )

    modification_key = computed_field(
        normalised.shape.enzyme_key.append("::")
        .append(normalised.shape.substrate_key)
        .append("::")
        .append(normalised.shape.residue),
        meaning=Omitted,
    )
    symbol = computed_field(normalised.shape.substrate_key, meaning=Omitted)
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
