"""Bind the motif resource's switch rows to the INTERACTS_WITH edge."""

from ekatlas import (
    STR,
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    NullableType,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.interacts_with__molecule import InteractsWithEdge
from project.relation.source.switches_elm.rows import SwitchesElmRows


rows = SwitchesElmRows.row_source()


switches_elm_interacts_with_binding = edge_binding(
    target=InteractsWithEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=row.id_a.alter_rows()
        .drop_null()
        .append("::INTERACTS_WITH::")
        .append(row.id_b.alter_rows().drop_null())
        .append("::")
        .append(row.switch_id.default_to(""))
        .append("::ELM"),
        source_build_key=row.id_a.alter_rows().drop_null(),
        target_build_key=row.id_b.alter_rows().drop_null(),
        properties=InteractsWithEdge(
            detection_method=row.switch_mechanism,
            detection_method_term=value_expression("unstated"),
            interaction_kind=row.switch_type,
            interaction_type_term=value_expression("unstated"),
            asserted_by=value_expression("ELM"),
            reference=row.pmid,
        ),
    ),
    name="switches_elm_interacts_with",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The switches_elm_rows relation fulfils the INTERACTS_WITH use as the "
                "link between two proteins a curated motif resource records in one "
                "switch: each row supplies one edge, keyed by the two participants and "
                "the switch, covering every switch the resource states between two "
                "proteins and carrying the switch's type and mechanism.",
                limitations=(
                    Limitation(
                        "The edge states that the resource records the two proteins in "
                        "one switch and not which side the switch affects; the affected "
                        "side and the modification are read but not carried."
                    ),
                ),
            ),
            claims=(Claim("One switch row between two proteins produces one edge."),),
        ),
    ),
)
