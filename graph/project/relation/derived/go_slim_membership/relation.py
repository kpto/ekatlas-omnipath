"""Each GO term and whether the generic slim selects it."""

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

from project.relation.source.go_ontology.terms import GoTerms
from project.relation.source.goslim_gen.terms import GoslimTerms


# The slim states the terms it selects and no parents; each term is read against
# the ontology that defines it, and a term the slim does not list is stated as not
# selected, because a slim is a complete selection.
joined = GoTerms.row_source().join(
    GoslimTerms.row_source(),
    on=lambda term, slim: (term.term_id, slim.term_id),
    how="left",
)


class GoSlimMembership(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="go_slim_membership",
        contract=Contract(
            definition=Definition(
                grain="one row per term the ontology defines",
                identity=("term_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read every gene-ontology term with whether the generic slim "
                    "selects it, so a consumer can restrict an annotation to the "
                    "high-level terms a broad reading is written in.",
                    limitations=(
                        Limitation(
                            "The slim states the terms it selects and no members it "
                            "excludes, so a term it does not list is stated as not "
                            "selected."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one term the ontology defines."),
                ),
            ),
        ),
    )

    term_id = computed_field(
        joined.shape.left.extract(lambda term: term.term_id),
        definition=FieldDefinition("The term's identifier."),
        meaning=Omitted,
    )
    term_name = computed_field(
        joined.shape.left.extract(lambda term: term.term_name),
        definition=FieldDefinition(
            "The term's name the ontology states.",
            null_meaning="The ontology states no name.",
        ),
        meaning=Omitted,
    )
    parent_id = computed_field(
        joined.shape.left.extract(lambda term: term.parent_id),
        definition=FieldDefinition(
            "The term's first parent the ontology states.",
            null_meaning="The ontology states no parent.",
        ),
        meaning=Omitted,
    )
    generic_slim = computed_field(
        joined.shape.right.extract(lambda slim: slim.term_id)
        .default_to("")
        .equals("")
        .not_(),
        definition=FieldDefinition(
            "Whether the generic slim lists the term.",
            null_meaning="The graph states whether the slim lists the term.",
        ),
        meaning=Omitted,
    )
