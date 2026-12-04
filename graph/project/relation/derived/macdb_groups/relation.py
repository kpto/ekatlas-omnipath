"""Each compound and the group the resource places it in, once."""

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

from project.expression.regex_capture import regex_capture
from project.relation.source.macdb_metabolites.compounds import MacdbMetabolites


rows = MacdbMetabolites.row_source()


class MacdbGroupKey(Shape):
    pubchem_cid: Selection[str]
    group: Selection[str]


# A compound identifier the file states in a form other than digits is not a
# PubChem identifier, so its captured value is null and group_by drops the row.
groups = rows.group_by(
    keys=MacdbGroupKey,
    by=lambda row: {
        "pubchem_cid": regex_capture(
            row.pubchem_cid.alter_rows().drop_null(),
            value_expression("^([0-9]+)$"),
        ),
        "group": row.group.default_to(""),
    },
)

group_key = groups.shape.by


class MacdbGroups(DerivedRelation(groups)):
    options = DerivedRelationOptions(
        name="macdb_groups",
        contract=Contract(
            definition=Definition(
                grain="one row per compound and group the resource states",
                identity=("pubchem_cid", "group"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the groups the resource places compounds in, one row per "
                    "compound and group, so a consumer can follow a compound to the "
                    "group the resource states.",
                    limitations=(
                        Limitation(
                            "A compound the resource runs under several names supplies "
                            "one row per group it states, and its names are not carried."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one compound the resource places in one group."
                    ),
                ),
            ),
        ),
    )

    pubchem_cid = computed_field(
        group_key.extract(lambda key: key.pubchem_cid),
        definition=FieldDefinition("The compound's PubChem identifier."),
        meaning=Omitted,
    )
    group = computed_field(
        group_key.extract(lambda key: key.group),
        definition=FieldDefinition(
            "The group the resource places the compound in.",
            null_meaning="The row states no group.",
        ),
        meaning=Omitted,
    )
