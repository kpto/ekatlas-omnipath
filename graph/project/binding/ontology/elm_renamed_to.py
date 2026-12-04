"""Bind the renames to the RENAMED_TO edge."""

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

from project.graph.ontology.renamed_to__ontology import RenamedToEdge
from project.relation.derived.elm_renamed_classes.relation import ElmRenamedClasses


rows = ElmRenamedClasses.row_source()


elm_renamed_to_binding = edge_binding(
    target=RenamedToEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("OBO:")
        .append(row.renamed_from.alter_rows().drop_null())
        .append("::RENAMED_TO::OBO:")
        .append(row.renamed_to.alter_rows().drop_null()),
        source_build_key=value_expression("OBO:").append(
            row.renamed_from.alter_rows().drop_null()
        ),
        target_build_key=value_expression("OBO:").append(
            row.renamed_to.alter_rows().drop_null()
        ),
        properties=RenamedToEdge(),
    ),
    name="elm_renamed_to",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The elm_renamed_classes relation fulfils the RENAMED_TO use as the "
                "link from a superseded identifier to the one the vocabulary now uses: "
                "each row supplies one edge, keyed by the two identifiers, covering "
                "every rename whose new identifier the vocabulary defines.",
                limitations=(
                    Limitation(
                        "A rename whose new identifier the vocabulary does not define "
                        "supplies no edge."
                    ),
                ),
            ),
            claims=(Claim("One rename row produces one edge."),),
        ),
    ),
)
