"""The complexes and the molecules each lists, one row per member."""

from typing import cast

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
from ekatlas.distribution.languages.data import RowSource

from project.relation.source.complex_portal.interactors import (
    ComplexPortalInteractorRows,
)
from project.relation.source.complex_portal_mouse.interactors import (
    ComplexPortalMouseInteractorRows,
)
from project.relation.source.complex_portal_rat.interactors import (
    ComplexPortalRatInteractorRows,
)


# The species' documents publish the same fields with the same types, so their
# rows stack; the cast states that shared read contract. An interactor the
# resource states without an accession cannot name a molecule, so the read keeps
# the rows that state one.
rows = (
    ComplexPortalInteractorRows.row_source()
    .union(
        cast(
            RowSource[ComplexPortalInteractorRows],
            ComplexPortalMouseInteractorRows.row_source(),
        )
    )
    .union(
        cast(
            RowSource[ComplexPortalInteractorRows],
            ComplexPortalRatInteractorRows.row_source(),
        )
    )
).where(lambda row: row.uniprot.default_to("").equals("").not_())


class ComplexPortalMemberKey(Shape):
    complex_key: Selection[str]
    member_accession: Selection[str]


# The resource names each complex's document after the complex, so the document's
# stem is the graph's key for the complex.
members = rows.group_by(
    keys=ComplexPortalMemberKey,
    by=lambda row: {
        "complex_key": row.source_file.alter_rows().drop_null().replace(".xml", ""),
        "member_accession": row.uniprot.alter_rows().drop_null(),
    },
)

member_key = members.shape.by


class ComplexPortalMembers(DerivedRelation(members)):
    options = DerivedRelationOptions(
        name="complex_portal_members",
        contract=Contract(
            definition=Definition(
                grain="one row per complex and molecule it lists",
                identity=("complex_key", "member_accession"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the molecules each complex lists, one row per member, so a "
                    "consumer can follow a complex to the molecules it contains.",
                    limitations=(
                        Limitation(
                            "The complex is keyed by its document's name, which the "
                            "resource gives the complex, rather than by the accession "
                            "the document states for it."
                        ),
                        Limitation(
                            "The complex's members are asserted as listed; the document "
                            "states stoichiometry and roles, which the graph does not "
                            "read here."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one molecule one complex lists, keyed by the "
                        "complex's document and the molecule's accession."
                    ),
                ),
            ),
        ),
    )

    complex_key = computed_field(
        member_key.extract(lambda key: key.complex_key),
        definition=FieldDefinition("The complex's document name, without its suffix."),
        meaning=Omitted,
    )
    member_accession = computed_field(
        member_key.extract(lambda key: key.member_accession),
        definition=FieldDefinition("The member molecule's accession."),
        meaning=Omitted,
    )
    complex_name = computed_field(
        member_key.extract(lambda key: key.complex_key),
        definition=FieldDefinition(
            "The name the resource gives the complex through its document."
        ),
        meaning=Omitted,
    )
