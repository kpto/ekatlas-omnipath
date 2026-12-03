"""Project each interaction row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.dgidb.interactions import DgidbInteractions
from project.relation.source.drugcentral.interactions import (
    DrugCentralInteractions,
)
from project.relation.source.gtp.interactions import GtpInteractions
from project.relation.derived.cancerdrugs_targets.relation import (
    CancerdrugsTargets,
)


interactions = DgidbInteractions.row_source()
drug_targets = DrugCentralInteractions.row_source()
cancer_pairs = CancerdrugsTargets.row_source()
ligand_targets = GtpInteractions.row_source()


class GeneSideRows(Stage(interactions)):
    options = StageOptions(
        name="gene_side_rows",
        definition=Definition(
            grain="one row per interaction report, naming the gene",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        interactions.shape.gene_name.alter_rows()
        .drop_null()
        .append("::")
        .append(interactions.shape.drug_concept_id.alter_rows().drop_null())
        .append("::")
        .append(
            interactions.shape.interaction_source_db_name.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            interactions.shape.gene_name.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class DrugSideRows(Stage(interactions)):
    options = StageOptions(
        name="drug_side_rows",
        definition=Definition(
            grain="one row per interaction report, naming the drug",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        interactions.shape.gene_name.alter_rows()
        .drop_null()
        .append("::")
        .append(interactions.shape.drug_concept_id.alter_rows().drop_null())
        .append("::")
        .append(
            interactions.shape.interaction_source_db_name.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    symbol = computed_field(
        interactions.shape.drug_concept_id.alter_rows().drop_null(), meaning=Omitted
    )
    namespace = computed_field(
        interactions.shape.drug_concept_id.alter_rows()
        .drop_null()
        .before_separator(":"),
        meaning=Omitted,
    )


class DrugCentralDrugRows(Stage(drug_targets)):
    options = StageOptions(
        name="drugcentral_drug_rows",
        definition=Definition(
            grain="one row per drug, target and activity, naming the drug",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        drug_targets.shape.struct_id.alter_rows()
        .drop_null()
        .append("::")
        .append(drug_targets.shape.accession.alter_rows().drop_null())
        .append("::")
        .append(drug_targets.shape.act_type.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("DRUGCENTRAL:").append(
            drug_targets.shape.struct_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("DRUGCENTRAL"), meaning=Omitted)


class DrugCentralTargetRows(Stage(drug_targets)):
    options = StageOptions(
        name="drugcentral_target_rows",
        definition=Definition(
            grain="one row per drug, target and activity, naming the target",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        drug_targets.shape.struct_id.alter_rows()
        .drop_null()
        .append("::")
        .append(drug_targets.shape.accession.alter_rows().drop_null())
        .append("::")
        .append(drug_targets.shape.act_type.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            drug_targets.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class GtpLigandRows(Stage(ligand_targets)):
    options = StageOptions(
        name="gtp_ligand_rows",
        definition=Definition(
            grain="one row per interaction, naming the ligand",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        ligand_targets.shape.ligand_id.alter_rows().drop_null()
        .append("::")
        .append(ligand_targets.shape.target_uniprot_id.alter_rows().drop_null())
        .append("::")
        .append(ligand_targets.shape.type.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("GTOP:").append(
            ligand_targets.shape.ligand_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("GTOP"), meaning=Omitted)


class GtpTargetRows(Stage(ligand_targets)):
    options = StageOptions(
        name="gtp_target_rows",
        definition=Definition(
            grain="one row per interaction, naming the target",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        ligand_targets.shape.ligand_id.alter_rows().drop_null()
        .append("::")
        .append(ligand_targets.shape.target_uniprot_id.alter_rows().drop_null())
        .append("::")
        .append(ligand_targets.shape.type.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            ligand_targets.shape.target_uniprot_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class CancerdrugsDrugRows(Stage(cancer_pairs)):
    options = StageOptions(
        name="cancerdrugs_drug_rows",
        definition=Definition(
            grain="one row per drug and target, naming the drug",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        cancer_pairs.shape.drug_key.append("::").append(
            cancer_pairs.shape.target_key
        ),
        meaning=Omitted,
    )
    symbol = computed_field(cancer_pairs.shape.drug_key, meaning=Omitted)
    namespace = computed_field(value_expression("DRUGBANK"), meaning=Omitted)


class CancerdrugsTargetRows(Stage(cancer_pairs)):
    options = StageOptions(
        name="cancerdrugs_target_rows",
        definition=Definition(
            grain="one row per drug and target, naming the target",
            identity=("interaction_key",),
        ),
    )

    interaction_key = computed_field(
        cancer_pairs.shape.drug_key.append("::").append(
            cancer_pairs.shape.target_key
        ),
        meaning=Omitted,
    )
    symbol = computed_field(cancer_pairs.shape.target_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)
