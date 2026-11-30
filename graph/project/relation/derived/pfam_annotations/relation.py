"""The protein-domain pairs, one row each."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, Selection, Shape,
    computed_field,
)

from project.relation.source.pfam_pdb.domains import PfamDomainRows


rows = PfamDomainRows.row_source()


class PfamPairKey(Shape):
    accession: Selection[str]
    term_id: Selection[str]
    term_name: Selection[str]


pairs = rows.group_by(
    keys=PfamPairKey,
    by=lambda row: {
        "accession": row.uniprot_accession.alter_rows().drop_null(),
        "term_id": row.pfam_accession.alter_rows().drop_null(),
        "term_name": row.pfam_name.alter_rows().drop_null(),
    },
)

pair_key = pairs.shape.by


class PfamAnnotations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="pfam_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per protein and domain it contains",
                identity=("accession", "term_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins and the domains they contain, one row each, so a "
                    "consumer can read a protein's parts.",
                    limitations=(
                        Limitation(
                            "A protein appears once per domain it contains; the residue "
                            "ranges the rows state are not carried."
                        ),
                    ),
                ),
                claims=(Claim("One row is one protein and one domain it contains."),),
            ),
        ),
    )

    accession = computed_field(
        pair_key.extract(lambda key: key.accession),
        definition=FieldDefinition("The protein's accession."),
        meaning=Omitted,
    )
    term_id = computed_field(
        pair_key.extract(lambda key: key.term_id),
        definition=FieldDefinition("The domain's accession."),
        meaning=Omitted,
    )
    term_name = computed_field(
        pair_key.extract(lambda key: key.term_name),
        definition=FieldDefinition("The domain's name."),
        meaning=Omitted,
    )
