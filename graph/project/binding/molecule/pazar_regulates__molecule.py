"""Bind the binding-site factor-target pairs to the REGULATES edge."""

from ekatlas import (
    FLOAT,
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

from project.graph.molecule.regulates__molecule import RegulatesEdge
from project.relation.derived.pazar_regulations.relation import PazarRegulations


regulations = PazarRegulations.row_source()


pazar_regulates_binding = edge_binding(
    target=RegulatesEdge,
    rows=regulations,
    bind=lambda row: EdgeValues(
        build_key=row.left_key.append("::REGULATES::")
        .append(row.right_key)
        .append("::")
        .append(row.asserted_by),
        source_build_key=row.left_key,
        target_build_key=row.right_key,
        properties=RegulatesEdge(
            weight=value_expression(None, logical_type=NullableType(FLOAT)),
            sign=value_expression(None, logical_type=NullableType(STR)),
            asserted_by=row.asserted_by,
        ),
    ),
    name="pazar_regulates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The pazar_regulations relation fulfils the REGULATES use as the link "
                "from the factor to the gene its binding sites are assigned to: each "
                "row supplies one edge, keyed by the pair and the source, covering "
                "every pair the resource's sites state.",
                limitations=(
                    Limitation(
                        "The edge states the pair and its source; it carries no sign "
                        "and no weight, because the resource states occupancy assays, "
                        "not an effect on the gene."
                    ),
                ),
            ),
            claims=(Claim("One factor-target pair yields one REGULATES edge."),),
        ),
    ),
)
