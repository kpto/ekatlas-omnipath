"""Project each role flag the source sets into one row per molecule and role."""

from ekatlas import (
    Definition,
    any_of,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.cellcellinteractions.proteins import CellCellProteins
from project.relation.source.cellphonedb.proteins import CellPhoneDbProteins


proteins = CellPhoneDbProteins.row_source()
adhesion = CellCellProteins.row_source()


class ReceptorRoleRows(Stage(
    proteins.where(lambda row: row.receptor.default_to("").equals("TRUE"))
)):
    options = StageOptions(
        name="receptor_role_rows",
        definition=Definition(
            grain="one row per molecule the source flags as a receptor",
            identity=("molecule_key",),
        ),
    )

    molecule_key = computed_field(proteins.shape.uniprot.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("UNIPROT:").append(proteins.shape.uniprot.alter_rows().drop_null()),
        meaning=Omitted,
    )
    category = computed_field(value_expression("receptor"), meaning=Omitted)
    aspect = computed_field(value_expression("functional"), meaning=Omitted)


class SecretedRoleRows(Stage(
    proteins.where(lambda row: row.secreted.default_to("").equals("TRUE"))
)):
    options = StageOptions(
        name="secreted_role_rows",
        definition=Definition(
            grain="one row per molecule the source flags as secreted",
            identity=("molecule_key",),
        ),
    )

    molecule_key = computed_field(proteins.shape.uniprot.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("UNIPROT:").append(proteins.shape.uniprot.alter_rows().drop_null()),
        meaning=Omitted,
    )
    category = computed_field(value_expression("secreted"), meaning=Omitted)
    aspect = computed_field(value_expression("locational"), meaning=Omitted)


class TransmembraneRoleRows(Stage(
    proteins.where(lambda row: row.transmembrane.default_to("").equals("TRUE"))
)):
    options = StageOptions(
        name="transmembrane_role_rows",
        definition=Definition(
            grain="one row per molecule the source flags as transmembrane",
            identity=("molecule_key",),
        ),
    )

    molecule_key = computed_field(proteins.shape.uniprot.alter_rows().drop_null(), meaning=Omitted)
    symbol = computed_field(
        value_expression("UNIPROT:").append(proteins.shape.uniprot.alter_rows().drop_null()),
        meaning=Omitted,
    )
    category = computed_field(value_expression("transmembrane"), meaning=Omitted)
    aspect = computed_field(value_expression("locational"), meaning=Omitted)


class EcmRoleRows(Stage(
    adhesion.where(
        lambda row: any_of(
            row.curated_protein_type.default_to("").equals("ECM"),
            row.curated_protein_type.default_to("").equals("ECM/Ligand"),
            row.curated_protein_type.default_to("").equals("ECM/Receptor"),
            row.curated_protein_type.default_to("").equals("ECM/Receptor/Ligand"),
        )
    )
)):
    options = StageOptions(
        name="ecm_role_rows",
        definition=Definition(
            grain="one row per molecule the resource flags as an ECM protein",
            identity=("molecule_key",),
        ),
    )

    molecule_key = computed_field(
        adhesion.shape.hgnc_symbol.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            adhesion.shape.hgnc_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    category = computed_field(value_expression("ecm"), meaning=Omitted)
    aspect = computed_field(value_expression("locational"), meaning=Omitted)


class LigandRoleRows(Stage(
    adhesion.where(
        lambda row: any_of(
            row.curated_protein_type.default_to("").equals("Ligand"),
            row.curated_protein_type.default_to("").equals("ECM/Ligand"),
            row.curated_protein_type.default_to("").equals("Receptor/Ligand"),
            row.curated_protein_type.default_to("").equals("ECM/Receptor/Ligand"),
        )
    )
)):
    options = StageOptions(
        name="cellcell_ligand_role_rows",
        definition=Definition(
            grain="one row per molecule the resource flags as a ligand",
            identity=("molecule_key",),
        ),
    )

    molecule_key = computed_field(
        adhesion.shape.hgnc_symbol.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            adhesion.shape.hgnc_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    category = computed_field(value_expression("ligand"), meaning=Omitted)
    aspect = computed_field(value_expression("functional"), meaning=Omitted)


class CellCellReceptorRoleRows(Stage(
    adhesion.where(
        lambda row: any_of(
            row.curated_protein_type.default_to("").equals("Receptor"),
            row.curated_protein_type.default_to("").equals("ECM/Receptor"),
            row.curated_protein_type.default_to("").equals("Receptor/Ligand"),
            row.curated_protein_type.default_to("").equals("ECM/Receptor/Ligand"),
        )
    )
)):
    options = StageOptions(
        name="cellcell_receptor_role_rows",
        definition=Definition(
            grain="one row per molecule the resource flags as a receptor",
            identity=("molecule_key",),
        ),
    )

    molecule_key = computed_field(
        adhesion.shape.hgnc_symbol.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            adhesion.shape.hgnc_symbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    category = computed_field(value_expression("receptor"), meaning=Omitted)
    aspect = computed_field(value_expression("functional"), meaning=Omitted)
