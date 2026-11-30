"""Bind the metabolite-sensor pairs to the LIGAND_RECEPTOR edge."""

from ekatlas import (
    BindingOptions, Claim, EdgeValues, Limitation, Meaning, Purpose,
    edge_binding, value_expression,
)

from project.graph.molecule.ligand_receptor__molecule import LigandReceptorEdge
from project.relation.source.metachatdb.sensors import MetachatdbSensors


rows = MetachatdbSensors.row_source()


metachatdb_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("HMDB:")
        .append(row.hmdb_id.alter_rows().drop_null())
        .append("::LIGAND_RECEPTOR::HGNC:")
        .append(row.sensor_gene.alter_rows().drop_null())
        .append("::MetaChatDB"),
        source_build_key=value_expression("HMDB:").append(
            row.hmdb_id.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.sensor_gene.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("MetaChatDB"),
        ),
    ),
    name="metachatdb_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The metabolite_sensors relation fulfils the LIGAND_RECEPTOR use as the "
                "link from a small molecule to the protein recorded to sense it: each row "
                "supplies one edge, keyed by the metabolite, the gene and the source.",
                limitations=(
                    Limitation(
                        "The metabolite is a ligand in the resource's sense; the edge "
                        "states no affinity and no effect."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)
