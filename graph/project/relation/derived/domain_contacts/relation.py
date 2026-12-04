"""The protein pairs a structure shows two interface families in contact between."""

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
)

from project.relation.derived.domain_contacts._resolve import ContactSecondRows


# A pair whose two chains resolve to the same protein supplies no edge: the edge
# is between two molecules, and a structure of one protein with itself states no
# pair.
rows = ContactSecondRows.row_source().where(
    lambda row: row.protein_a.alter_rows()
    .drop_null()
    .equals(row.protein_b.alter_rows().drop_null())
    .not_()
)


class ContactPairKey(Shape):
    pdb: Selection[str]
    protein_a: Selection[str]
    protein_b: Selection[str]


pairs = rows.group_by(
    keys=ContactPairKey,
    by=lambda row: {
        "pdb": row.pdb,
        "protein_a": row.protein_a,
        "protein_b": row.protein_b,
    },
)

pair_key = pairs.shape.by


class DomainContacts(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="domain_contacts",
        contract=Contract(
            definition=Definition(
                grain="one row per structure and the two proteins it maps to",
                identity=("pdb", "protein_a", "protein_b"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the protein pairs a structure shows two interface families "
                    "in contact between, whether a domain and a domain or a domain and "
                    "a motif, with the two chains resolved to the proteins they map to, "
                    "so a consumer can follow a molecule to another the same structure "
                    "places with it.",
                    limitations=(
                        Limitation(
                            "The pair is present only where both chains resolve through "
                            "the structure-to-protein table, so the count is smaller "
                            "than the resource's own instance count."
                        ),
                        Limitation(
                            "The pair is the interface families' contact in one "
                            "structure, not a claim that the proteins interact in any "
                            "cell."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one structure and the two proteins the chains it "
                        "holds resolve to."
                    ),
                ),
            ),
        ),
    )

    pdb = computed_field(
        pair_key.extract(lambda key: key.pdb),
        definition=FieldDefinition("The structure's identifier."),
        meaning=Omitted,
    )
    protein_a = computed_field(
        pair_key.extract(lambda key: key.protein_a),
        definition=FieldDefinition("The first protein's accession."),
        meaning=Omitted,
    )
    protein_b = computed_field(
        pair_key.extract(lambda key: key.protein_b),
        definition=FieldDefinition("The second protein's accession."),
        meaning=Omitted,
    )
