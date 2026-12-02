"""Project each association or site row onto the molecule it is about."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.disgenet.gene_disease import DisgenetAssociations
from project.relation.derived.humsavar_variants.relation import (
    HumsavarVariants,
)
from project.relation.source.iptmnet.ptm_sites import IptmnetSites
from project.relation.source.psite_ub.sites import PsiteUbiquitinationSites


associations = DisgenetAssociations.row_source()
sites = IptmnetSites.row_source()
variants = HumsavarVariants.row_source()
sites_ub = PsiteUbiquitinationSites.row_source()


class AnnotatedGeneRows(Stage(associations)):
    options = StageOptions(
        name="annotated_gene_rows",
        definition=Definition(
            grain="one row per gene, disease and asserting curation",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        associations.shape.geneid.alter_rows().drop_null()
        .append("::")
        .append(associations.shape.diseaseid.alter_rows().drop_null())
        .append("::")
        .append(associations.shape.source.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("ENTREZ:").append(
            associations.shape.geneid.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("ENTREZ"), meaning=Omitted)


class IptmnetProteinRows(Stage(sites)):
    options = StageOptions(
        name="iptmnet_protein_rows",
        definition=Definition(
            grain="one row per site and attributed source",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        sites.shape.accession.alter_rows().drop_null()
        .append("::")
        .append(sites.shape.residue.alter_rows().drop_null())
        .append("::")
        .append(sites.shape.modification_type.alter_rows().drop_null())
        .append("::")
        .append(sites.shape.source_identifier.default_to("")),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            sites.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class HumsavarProteinRows(Stage(variants)):
    options = StageOptions(
        name="humsavar_protein_rows",
        definition=Definition(
            grain="one row per variant",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        variants.shape.ft_id, meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            variants.shape.accession
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class PsiteUbiquitinationProteinRows(Stage(sites_ub)):
    options = StageOptions(
        name="psite_ubiquitination_protein_rows",
        definition=Definition(
            grain="one row per site",
            identity=("anchor_key",),
        ),
    )

    anchor_key = computed_field(
        sites_ub.shape.site_grp_id.alter_rows().drop_null(), meaning=Omitted
    )
    symbol = computed_field(
        value_expression("UNIPROT:").append(
            sites_ub.shape.acc_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
