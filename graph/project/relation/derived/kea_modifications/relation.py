"""The kinase-substrate pairs with the residue each states, one row per pair."""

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
from project.relation.source.kea.kinase_substrates import KeaKinaseSubstrates


rows = KeaKinaseSubstrates.row_source()


class KeaModificationKey(Shape):
    enzyme_key: Selection[str]
    substrate_key: Selection[str]
    residue: Selection[str]
    attributed_to: Selection[str]


pairs = rows.group_by(
    keys=KeaModificationKey,
    by=lambda row: {
        "enzyme_key": value_expression("HGNC:").append(
            row.kinase.alter_rows().drop_null()
        ),
        "substrate_key": value_expression("HGNC:").append(
            regex_capture(
                row.substrate_site.alter_rows().drop_null(),
                value_expression("^([^_]+)_"),
            )
        ),
        "residue": regex_capture(
            row.substrate_site.alter_rows().drop_null(),
            value_expression("^[^_]+_(.+)$"),
        ),
        "attributed_to": row.database.alter_rows().drop_null(),
    },
)

pair_key = pairs.shape.by


class KeaModifications(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="kea_modifications",
        contract=Contract(
            definition=Definition(
                grain="one row per kinase, substrate and residue, attributed database",
                identity=("enzyme_key", "substrate_key", "residue", "attributed_to"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the kinase-substrate pairs with the residue each one "
                    "modifies, one row per pair, residue and attributed database, so a "
                    "consumer can follow which enzymes act on a protein and at which "
                    "residue.",
                    limitations=(
                        Limitation(
                            "A pair the resource repeats across publications supplies "
                            "one row per attributed database, so the row does not say "
                            "what evidence supports it."
                        ),
                        Limitation(
                            "The molecules are keyed by gene symbol, not by an "
                            "accession, because the file states symbols."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one kinase, substrate and residue the resource "
                        "states."
                    ),
                ),
            ),
        ),
    )

    enzyme_key = computed_field(
        pair_key.extract(lambda key: key.enzyme_key),
        definition=FieldDefinition("The kinase's symbol, with its system."),
        meaning=Omitted,
    )
    substrate_key = computed_field(
        pair_key.extract(lambda key: key.substrate_key),
        definition=FieldDefinition("The substrate's symbol, with its system."),
        meaning=Omitted,
    )
    residue = computed_field(
        pair_key.extract(lambda key: key.residue),
        definition=FieldDefinition("The modified residue the row states."),
        meaning=Omitted,
    )
    attributed_to = computed_field(
        pair_key.extract(lambda key: key.attributed_to),
        definition=FieldDefinition(
            "The database the resource attributes the row to."
        ),
        meaning=Omitted,
    )
