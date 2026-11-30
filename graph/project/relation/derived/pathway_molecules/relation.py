"""The molecules the pathway membership places, one row each."""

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

from project.relation.derived.pathway_molecules._members import PathwayMemberRows


member_rows = PathwayMemberRows.row_source()


class PathwayMolecules(DerivedRelation(member_rows)):
    options = DerivedRelationOptions(
        name="pathway_molecules",
        contract=Contract(
            definition=Definition(
                grain="one row per molecule placed in at least one pathway",
                identity=("symbol",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the molecules the pathway membership places, one row each, so "
                    "a consumer can start from a molecule.",
                    limitations=(
                        Limitation(
                            "The key is the accession with its system; the same "
                            "molecule under two systems is two rows."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one molecule placed in at least one pathway."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        member_rows.shape.symbol,
        definition=FieldDefinition(
            "The molecule's accession with its accession system."
        ),
        meaning=Omitted,
    )
    namespace = computed_field(
        member_rows.shape.namespace,
        definition=FieldDefinition(
            "The accession system the molecule's accession belongs to."
        ),
        meaning=Omitted,
    )
