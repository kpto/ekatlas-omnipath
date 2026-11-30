"""The domain vocabulary the rows name, one row per domain."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, Selection, Shape,
    computed_field,
)

from project.relation.source.pfam_pdb.domains import PfamDomainRows


rows = PfamDomainRows.row_source()


class PfamTermKey(Shape):
    term_id: Selection[str]
    term_name: Selection[str]


terms = rows.group_by(
    keys=PfamTermKey,
    by=lambda row: {
        "term_id": row.pfam_accession.alter_rows().drop_null(),
        "term_name": row.pfam_name.alter_rows().drop_null(),
    },
)

term_key = terms.shape.by


class PfamTerms(DerivedRelation(terms)):
    options = DerivedRelationOptions(
        name="pfam_terms",
        contract=Contract(
            definition=Definition(grain="one row per domain accession and name", identity=("term_id", "term_name")),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the domain vocabulary the rows name, one row per accession, so "
                    "the identifier an annotation carries can be read.",
                    limitations=(
                        Limitation(
                            "The names come from the mapping rows, which state one name "
                            "per accession; the vocabulary's own file is not read."
                        ),
                    ),
                ),
                claims=(Claim("One row is one domain accession and the name the rows state."),),
            ),
        ),
    )

    term_id = computed_field(
        term_key.extract(lambda key: key.term_id),
        definition=FieldDefinition("The domain's accession."),
        meaning=Omitted,
    )
    term_name = computed_field(
        term_key.extract(lambda key: key.term_name),
        definition=FieldDefinition("The domain's name."),
        meaning=Omitted,
    )
