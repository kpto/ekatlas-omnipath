"""Emit identity links from rows that state two systems at once.

A source that names the same molecule in two systems states the cross-reference
itself, so the link needs no other table and no join: the row is the evidence.
Each stage reads one such source and emits its pair on the shared shape.
"""

from ekatlas import Definition, Omitted, Stage, StageOptions, computed_field, value_expression

from project.relation.source.disgenet.gene_disease import DisgenetAssociations
from project.relation.source.hiii14.interactions import Hiii14Interactions
from project.relation.source.hsn.signalling import HsnSignalling
from project.relation.source.htri.regulations import HtriRegulations
from project.relation.source.drugcentral.interactions import DrugCentralInteractions
from project.relation.source.signor.actions import SignorActions


diseases = DisgenetAssociations.row_source()
drugs = DrugCentralInteractions.row_source()
actions = SignorActions.row_source()
signalling = HsnSignalling.row_source()
screened = Hiii14Interactions.row_source()
regulated = HtriRegulations.row_source()


class EntrezToSymbolRows(Stage(diseases)):
    options = StageOptions(
        name="entrez_to_symbol_rows",
        definition=Definition(
            grain="one row per gene identifier and the symbol it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        diseases.shape.geneid.alter_rows()
        .drop_null()
        .append("::")
        .append(diseases.shape.genesymbol.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(diseases.shape.geneid.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            diseases.shape.genesymbol.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class SymbolToAccessionRows(Stage(drugs)):
    options = StageOptions(
        name="symbol_to_accession_rows",
        definition=Definition(
            grain="one row per gene symbol and the accession it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        drugs.shape.gene.alter_rows()
        .drop_null()
        .append("::")
        .append(drugs.shape.accession.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HGNC:").append(drugs.shape.gene.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(
            drugs.shape.accession.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class ActionSymbolToAccessionRows(Stage(
    actions.where(lambda row: row.databasea.default_to("").equals("UNIPROT"))
)):
    options = StageOptions(
        name="action_symbol_to_accession_rows",
        definition=Definition(
            grain="one row per molecule name and the accession stated beside it",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        actions.shape.entitya.alter_rows()
        .drop_null()
        .append("::")
        .append(actions.shape.ida.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("HGNC:").append(actions.shape.entitya.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("UNIPROT:").append(actions.shape.ida.alter_rows().drop_null()),
        meaning=Omitted,
    )


class NetworkIdentifierToSymbolRows(Stage(signalling)):
    options = StageOptions(
        name="network_identifier_to_symbol_rows",
        definition=Definition(
            grain="one row per gene identifier and the symbol it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        signalling.shape.entrez_a.alter_rows()
        .drop_null()
        .append("::")
        .append(signalling.shape.sym_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(signalling.shape.entrez_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(signalling.shape.sym_a.alter_rows().drop_null()),
        meaning=Omitted,
    )


class ScreenIdentifierToSymbolRows(Stage(screened)):
    options = StageOptions(
        name="screen_identifier_to_symbol_rows",
        definition=Definition(
            grain="one row per screen participant's identifier and its symbol",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        screened.shape.entrez_gene_ida.alter_rows()
        .drop_null()
        .append("::")
        .append(screened.shape.gene_symbol_a.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(
            screened.shape.entrez_gene_ida.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            screened.shape.gene_symbol_a.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class ScreenPartnerIdentifierToSymbolRows(Stage(screened)):
    options = StageOptions(
        name="screen_partner_identifier_to_symbol_rows",
        definition=Definition(
            grain="one row per screen partner's identifier and its symbol",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        screened.shape.entrez_gene_idb.alter_rows()
        .drop_null()
        .append("::")
        .append(screened.shape.gene_symbol_b.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(
            screened.shape.entrez_gene_idb.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            screened.shape.gene_symbol_b.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class RegulatorIdentifierToSymbolRows(Stage(regulated)):
    options = StageOptions(
        name="regulator_identifier_to_symbol_rows",
        definition=Definition(
            grain="one row per regulator's identifier and the symbol it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        regulated.shape.geneid_tf.alter_rows()
        .drop_null()
        .append("::")
        .append(regulated.shape.symbol_tf.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(
            regulated.shape.geneid_tf.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            regulated.shape.symbol_tf.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class RegulatedIdentifierToSymbolRows(Stage(regulated)):
    options = StageOptions(
        name="regulated_identifier_to_symbol_rows",
        definition=Definition(
            grain="one row per target's identifier and the symbol it is stated with",
            identity=("link_key",),
        ),
    )

    link_key = computed_field(
        regulated.shape.geneid_tg.alter_rows()
        .drop_null()
        .append("::")
        .append(regulated.shape.symbol_tg.alter_rows().drop_null()),
        meaning=Omitted,
    )
    source_symbol = computed_field(
        value_expression("ENTREZ:").append(
            regulated.shape.geneid_tg.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    canonical_symbol = computed_field(
        value_expression("HGNC:").append(
            regulated.shape.symbol_tg.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
