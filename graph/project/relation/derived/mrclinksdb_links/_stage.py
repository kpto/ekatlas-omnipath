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


receptors = MrclinksdbInteractions.row_source()
carriers = MrclinksdbTransporters.row_source()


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
