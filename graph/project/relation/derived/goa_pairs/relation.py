"""The annotations with their term resolved onto the vocabulary."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, computed_field,
)

from project.relation.source.go_ontology.terms import GoTerms
from project.relation.source.goa.annotations import GoaAnnotations


rows = GoaAnnotations.row_source()

joined = rows.join(
    GoTerms.row_source(),
    on=lambda annotation, term: (annotation.go_id, term.term_id),
    how="inner",
)


class GoaPairs(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="goa_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per protein and term whose term the vocabulary publishes",
                identity=("accession", "go_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the annotations with the term resolved onto the vocabulary's "
                    "name, so the identifier a record carries can be read.",
                    limitations=(
                        Limitation(
                            "A row whose term the vocabulary does not publish is absent "
                            "rather than guessed."
                        ),
                    ),
                ),
                claims=(Claim("One row is one protein and one term the graph can name."),),
            ),
        ),
    )

    accession = computed_field(
        joined.shape.left.extract(lambda annotation: annotation.accession).alter_rows()
        .drop_null(),
        definition=FieldDefinition("The protein's accession."),
        meaning=Omitted,
    )
    go_id = computed_field(
        joined.shape.left.extract(lambda annotation: annotation.go_id).alter_rows()
        .drop_null(),
        definition=FieldDefinition("The term's identifier."),
        meaning=Omitted,
    )
    aspect = computed_field(
        joined.shape.left.extract(lambda annotation: annotation.aspect),
        definition=FieldDefinition("The ontology aspect the row states."),
        meaning=Omitted,
    )
    term_name = computed_field(
        joined.shape.right.extract(lambda term: term.term_name),
        definition=FieldDefinition("The term's name as the vocabulary states it."),
        meaning=Omitted,
    )
