"""Bind the regulation rows to the REGULATES edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.regulates__molecule import RegulatesEdge
from project.relation.source.collectri.targets import CollecTriTargets


targets = CollecTriTargets.row_source()


regulates_binding = edge_binding(
    target=RegulatesEdge,
    rows=targets,
    bind=lambda row: EdgeValues(
        build_key=(
            value_expression("HGNC:")
            .append(row.source.alter_rows().drop_null())
            .append("::REGULATES::")
            .append(row.target.alter_rows().drop_null())
        ),
        source_build_key=(
            value_expression("HGNC:").append(
                row.source.alter_rows().drop_null()
            )
        ),
        target_build_key=(
            value_expression("HGNC:").append(
                row.target.alter_rows().drop_null()
            )
        ),
        properties=RegulatesEdge(
            sign=row.sign_decision,
            weight=row.weight,
            asserted_by=row.resources,
        ),
    ),
    name="collec_tri_regulates",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The CollecTriTargets relation fulfils the REGULATES use as the link "
                "from the transcription factor to the target gene the source states: "
                "each row supplies one edge, keyed by the pair, covering every "
                "regulation in the source, and the edge carries the source's sign, "
                "weight and the sets that assert it.",
                limitations=(
                    Limitation(
                        "A pair the source repeats supplies one edge whose values are "
                        "whichever the source writes, not a merge of two rows."
                    ),
                    Limitation(
                        "The source's sign column carries its decision label - the "
                        "values it writes are 'default activation', 'PMID' and "
                        "'regulon' - so the edge's sign states how the source decided, "
                        "not whether the regulation activates or represses. F-20."
                    ),
                ),
            ),
            claims=(Claim("One source row produces one REGULATES edge."),),
        ),
    ),
)
