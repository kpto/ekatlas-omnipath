"""Project each interaction source onto the neutral assertion shape."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.derived.binary_interactions.relation import (
    BinaryInteractions,
)
from project.relation.source.hid.interactions import HidInteractions
from project.relation.source.hprd.interactions import HprdInteractions
from project.relation.source.hiii14.interactions import Hiii14Interactions
from project.relation.source.hsn.signalling import HsnSignalling
from project.relation.source.i3d.interactions import I3dInteractions
from project.relation.source.pwcommons.interactions import PwCommonsInteractions


biogrid = BinaryInteractions.row_source()
pathway_commons = PwCommonsInteractions.row_source()
structures = I3dInteractions.row_source()
literature = HidInteractions.row_source()
curated = HprdInteractions.row_source()
signalling = HsnSignalling.row_source()
screened = Hiii14Interactions.row_source()


class BiogridAssertionRows(Stage(biogrid)):
    options = StageOptions(
        name="biogrid_assertion_rows",
        definition=Definition(
            grain="one row per interaction record, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        biogrid.shape.biogrid_interaction_id.alter_rows()
        .drop_null()
        .append("::")
        .append(biogrid.shape.experimental_system.alter_rows().drop_null())
        .append("::")
        .append(biogrid.shape.pubmed_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(
            biogrid.shape.official_symbol_interactor_a.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("HGNC:").append(
            biogrid.shape.official_symbol_interactor_b.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        biogrid.shape.source_database.default_to("BIOGRID"), meaning=Omitted
    )


class PathwayCommonsAssertionRows(Stage(pathway_commons)):
    options = StageOptions(
        name="pathway_commons_assertion_rows",
        definition=Definition(
            grain="one row per interacting pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        pathway_commons.shape.interactor_a.alter_rows()
        .drop_null()
        .append("::")
        .append(pathway_commons.shape.interactor_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(
            pathway_commons.shape.interactor_a.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("HGNC:").append(
            pathway_commons.shape.interactor_b.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        value_expression("PathwayCommons"), meaning=Omitted
    )


class StructureAssertionRows(Stage(structures)):
    options = StageOptions(
        name="structure_assertion_rows",
        definition=Definition(
            grain="one row per structure-derived pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        structures.shape.prot_a.alter_rows()
        .drop_null()
        .append("::")
        .append(structures.shape.prot_b.alter_rows().drop_null())
        .append("::")
        .append(structures.shape.pdb_id.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("UNIPROT:").append(structures.shape.prot_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("UNIPROT:").append(structures.shape.prot_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("i3d"), meaning=Omitted)


class LiteratureAssertionRows(Stage(literature)):
    options = StageOptions(
        name="literature_assertion_rows",
        definition=Definition(
            grain="one row per literature-derived pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        literature.shape.gene_a.alter_rows()
        .drop_null()
        .append("::")
        .append(literature.shape.gene_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("ENSEMBL:").append(literature.shape.gene_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("ENSEMBL:").append(literature.shape.gene_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("Lit-BM"), meaning=Omitted)


class HprdAssertionRows(Stage(curated)):
    options = StageOptions(
        name="hprd_assertion_rows",
        definition=Definition(
            grain="one row per curated pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        curated.shape.symbol_a.alter_rows()
        .drop_null()
        .append("::")
        .append(curated.shape.symbol_b.alter_rows().drop_null())
        .append("::")
        .append(curated.shape.references.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(curated.shape.symbol_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("HGNC:").append(curated.shape.symbol_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("HPRD"), meaning=Omitted)


class SignallingAssertionRows(Stage(signalling)):
    options = StageOptions(
        name="signalling_assertion_rows",
        definition=Definition(
            grain="one row per directed signalling pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        signalling.shape.sym_a.alter_rows()
        .drop_null()
        .append("::")
        .append(signalling.shape.sym_b.alter_rows().drop_null())
        .append("::")
        .append(signalling.shape.sign.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(signalling.shape.sym_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("HGNC:").append(signalling.shape.sym_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("WangLab"), meaning=Omitted)


class ScreenAssertionRows(Stage(screened)):
    options = StageOptions(
        name="screen_assertion_rows",
        definition=Definition(
            grain="one row per screened pair, as a pair assertion",
            identity=("assertion_key",),
        ),
    )

    assertion_key = computed_field(
        screened.shape.entrez_gene_ida.alter_rows()
        .drop_null()
        .append("::")
        .append(screened.shape.entrez_gene_idb.alter_rows().drop_null()),
        meaning=Omitted,
    )
    left_key = computed_field(
        value_expression("HGNC:").append(
            screened.shape.gene_symbol_a.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    right_key = computed_field(
        value_expression("HGNC:").append(
            screened.shape.gene_symbol_b.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    asserted_by = computed_field(value_expression("HI-II-14"), meaning=Omitted)
