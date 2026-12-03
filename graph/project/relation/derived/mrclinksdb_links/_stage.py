"""Project each link row onto the metabolite and the protein, keyed by system."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.source.mrclinksdb.interactions import (
    MrclinksdbInteractions,
)
from project.relation.source.mrclinksdb.transporters import (
    MrclinksdbTransporters,
)
from project.relation.source.mrclinksdb.mouse_interactions import (
    MrclinksdbMouseInteractions,
)
from project.relation.source.mrclinksdb.mouse_transporters import (
    MrclinksdbMouseTransporters,
)


receptors = MrclinksdbInteractions.row_source()
carriers = MrclinksdbTransporters.row_source()
mouse_receptors = MrclinksdbMouseInteractions.row_source()
mouse_carriers = MrclinksdbMouseTransporters.row_source()


class ReceptorLinkRows(Stage(receptors)):
    options = StageOptions(
        name="receptor_link_rows",
        definition=Definition(
            grain="one row per metabolite and receptor link",
            identity=("metabolite_key", "protein_key"),
        ),
    )

    metabolite_key = computed_field(
        value_expression("HMDB:").append(
            receptors.shape.hmdb_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    protein_key = computed_field(
        value_expression("UNIPROT:").append(
            receptors.shape.receptor_uniprot_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class TransporterLinkRows(Stage(carriers)):
    options = StageOptions(
        name="transporter_link_rows",
        definition=Definition(
            grain="one row per metabolite and transporter link",
            identity=("metabolite_key", "protein_key"),
        ),
    )

    metabolite_key = computed_field(
        value_expression("HMDB:").append(
            carriers.shape.hmdb_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    protein_key = computed_field(
        value_expression("UNIPROT:").append(
            carriers.shape.uniprot_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class MouseReceptorLinkRows(Stage(mouse_receptors)):
    options = StageOptions(
        name="mouse_receptor_link_rows",
        definition=Definition(
            grain="one row per metabolite and receptor link",
            identity=("metabolite_key", "protein_key"),
        ),
    )

    metabolite_key = computed_field(
        value_expression("HMDB:").append(
            mouse_receptors.shape.hmdb_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    protein_key = computed_field(
        value_expression("UNIPROT:").append(
            mouse_receptors.shape.receptor_uniprot_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )


class MouseTransporterLinkRows(Stage(mouse_carriers)):
    options = StageOptions(
        name="mouse_transporter_link_rows",
        definition=Definition(
            grain="one row per metabolite and transporter link",
            identity=("metabolite_key", "protein_key"),
        ),
    )

    metabolite_key = computed_field(
        value_expression("HMDB:").append(
            mouse_carriers.shape.hmdb_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    protein_key = computed_field(
        value_expression("UNIPROT:").append(
            mouse_carriers.shape.mouse_uniprot.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
