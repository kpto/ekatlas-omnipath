"""The normalised modification sites, keyed by enzyme, substrate and residue."""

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
    all_of,
    computed_field,
    value_expression,
)

from project.relation.source.protmapper.modifications import ProtmapperRows


# A row is read when the enzyme is stated in the UniProt namespace and both ends,
# the residue and the position are present.
rows = ProtmapperRows.row_source().where(
    lambda row: all_of(
        row.control_id.default_to("").equals("").not_(),
        row.substrate_id.default_to("").equals("").not_(),
        row.residue_type.default_to("").equals("").not_(),
        row.residue_position.default_to("").equals("").not_(),
    )
)


class ProtmapperModificationKey(Shape):
    enzyme_key: Selection[str]
    substrate_key: Selection[str]
    residue: Selection[str]


# The same site may be stated through several sources; the graph keeps one row
# per enzyme, substrate and residue.
pairs = rows.group_by(
    keys=ProtmapperModificationKey,
    by=lambda row: {
        "enzyme_key": value_expression("UNIPROT:").append(
            row.control_id.default_to("")
        ),
        "substrate_key": value_expression("UNIPROT:").append(
            row.substrate_id.default_to("")
        ),
        "residue": row.residue_type.default_to("").append(
            row.residue_position.default_to("")
        ),
    },
)

pair_key = pairs.shape.by


class ProtmapperModifications(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="protmapper_modifications",
        contract=Contract(
            definition=Definition(
                grain="one row per enzyme, substrate and residue",
                identity=("enzyme_key", "substrate_key", "residue"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the modification sites the resource normalised, one row per "
                    "enzyme, substrate and residue, so a consumer can follow which "
                    "enzymes act on a protein and at which residue, in the accession "
                    "system the resource resolved them to.",
                    limitations=(
                        Limitation(
                            "The resource lists the sources it drew from and a belief "
                            "for each site; the graph reads the site and not the "
                            "evidence, so a site one source states and a site four "
                            "state look alike."
                        ),
                        Limitation(
                            "The molecules are keyed by UniProt accession; a site the "
                            "resource resolved to an accession the graph does not "
                            "otherwise hold adds a molecule."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one enzyme, substrate and residue the resource "
                        "normalised."
                    ),
                ),
            ),
        ),
    )

    enzyme_key = computed_field(
        pair_key.extract(lambda key: key.enzyme_key),
        definition=FieldDefinition("The enzyme's accession with its system."),
        meaning=Omitted,
    )
    substrate_key = computed_field(
        pair_key.extract(lambda key: key.substrate_key),
        definition=FieldDefinition("The substrate's accession with its system."),
        meaning=Omitted,
    )
    residue = computed_field(
        pair_key.extract(lambda key: key.residue),
        definition=FieldDefinition("The modified residue, one letter and its position."),
        meaning=Omitted,
    )
