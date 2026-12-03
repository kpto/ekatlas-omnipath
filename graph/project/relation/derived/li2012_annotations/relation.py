"""The predicted writer per substrate position, one row per site and writer."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    Selection,
    Shape,
    computed_field,
    value_expression,
)

from project.relation.source.li2012.sites import Li2012Sites


rows = Li2012Sites.row_source()


class Li2012Key(Shape):
    substrate: Selection[str]
    position: Selection[str]
    writer: Selection[str]


# The substrate and its position share one cell joined by a slash; the graph
# reads the two parts and the writer.
pairs = rows.group_by(
    keys=Li2012Key,
    by=lambda row: {
        "substrate": row.protein_py_positions.alter_rows()
        .drop_null()
        .before_separator("/"),
        "position": row.protein_py_positions.alter_rows()
        .drop_null()
        .after_separator("/"),
        "writer": row.tk_writers.default_to(""),
    },
)

pair_key = pairs.shape.by


class Li2012Annotations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="li2012_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per substrate, position and predicted writer",
                identity=("substrate", "position", "writer"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the writer the resource predicts for each substrate position, "
                    "one row per site and writer, so a consumer can read which kinases a "
                    "position is predicted to be written by.",
                    limitations=(
                        Limitation(
                            "The writer is the resource's own word, a mix of single "
                            "kinases and kinase groups, and is not resolved onto a gene."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one substrate, position and predicted writer."),
                ),
            ),
        ),
    )

    substrate = computed_field(
        pair_key.extract(lambda key: key.substrate),
        definition=FieldDefinition("The substrate's accession."),
        meaning=Omitted,
    )
    position = computed_field(
        pair_key.extract(lambda key: key.position),
        definition=FieldDefinition(
            "The position the resource states, as it writes it.",
        ),
        meaning=Omitted,
    )
    writer = computed_field(
        pair_key.extract(lambda key: key.writer),
        definition=FieldDefinition(
            "The predicted writer, as the resource writes it.",
        ),
        meaning=Omitted,
    )
