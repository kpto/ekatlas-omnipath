"""Bind the transcription-factor rows to the annotation record."""

from ekatlas import (
    STR,
    BindingOptions,
    Claim,
    Limitation,
    Meaning,
    NodeValues,
    NullableType,
    Purpose,
    node_binding,
    value_expression,
)

from project.graph.annotation.node import AnnotationNode
from project.relation.source.vaquerizales2009.transcription_factors import (
    VaquerizalesRows,
)


rows = VaquerizalesRows.row_source()


vaquerizales_annotation_binding = node_binding(
    target=AnnotationNode,
    rows=rows,
    bind=lambda row: NodeValues(
        build_key=value_expression("VQ2009:").append(
            row.hgnc_symbol.alter_rows().drop_null()
        ),
        properties=AnnotationNode(
            label=value_expression("transcription factor"),
            value=row.tf_class,
            source=value_expression("Vaquerizales 2009 census"),
            term=value_expression(None, logical_type=NullableType(STR)),
        ),
    ),
    name="vaquerizales_annotation",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The vaquerizales_rows relation fulfils the annotation use as one thing "
                "the census asserts about a gene: each row supplies one annotation, keyed "
                "by the gene, covering every locus the census states a symbol for.",
                limitations=(
                    Limitation(
                        "The class is the census's own word and is stated in no "
                        "vocabulary, so the annotation carries no term; the DNA-binding "
                        "family is not carried."
                    ),
                ),
            ),
            claims=(Claim("One census row produces one annotation node."),),
        ),
    ),
)
