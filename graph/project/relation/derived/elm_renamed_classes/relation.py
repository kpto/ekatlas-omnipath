"""Each rename whose new identifier the vocabulary defines."""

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
    computed_field,
)

from project.relation.source.elm_class.classes import ElmClasses
from project.relation.source.elm_depr.renames import ElmRenames


# A rename whose new identifier the vocabulary does not define names no term to
# reach, so it supplies no row.
joined = ElmRenames.row_source().join(
    ElmClasses.row_source(),
    on=lambda rename, term: (rename.renamed_to, term.elm_identifier),
    how="inner",
)


class ElmRenamedClasses(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="elm_renamed_classes",
        contract=Contract(
            definition=Definition(
                grain="one row per renamed identifier whose new one is defined",
                identity=("renamed_from",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the renames whose new identifier the vocabulary defines, one "
                    "row per old and new identifier, so a consumer holding an old "
                    "identifier reaches the term the vocabulary now uses.",
                    limitations=(
                        Limitation(
                            "A rename whose new identifier the vocabulary does not "
                            "define supplies no row."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one superseded identifier and the defined identifier "
                        "it is renamed to."
                    ),
                ),
            ),
        ),
    )

    renamed_from = computed_field(
        joined.shape.left.extract(lambda rename: rename.renamed_from),
        definition=FieldDefinition("The superseded identifier."),
        meaning=Omitted,
    )
    renamed_to = computed_field(
        joined.shape.right.extract(lambda term: term.elm_identifier),
        definition=FieldDefinition("The identifier the vocabulary now uses."),
        meaning=Omitted,
    )
