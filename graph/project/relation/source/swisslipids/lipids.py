"""The lipid rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.swisslipids import Swisslipids


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class SwisslipidsLipids(SourceRelation[Swisslipids]):
    options = SourceRelationOptions(
        name="swisslipids_lipids",
        contract=Contract(
            definition=Definition(
                grain="one row per lipid the resource catalogues",
                identity=("lipid_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the lipids the resource catalogues, one row per lipid, with the "
                    "identifiers it carries in neighbouring systems.",
                    limitations=(
                        Limitation(
                            "A row may carry no identifier in a system; the graph reads "
                            "the systems it states and leaves the rest."
                        ),
                    ),
                ),
            ),
        ),
    )

    lipid_id: Field[str] = field(
        name="lipid_id",
        definition=_text(
            "The resource's own lipid identifier.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    name: Field[str] = field(
        definition=_text("The lipid's name.", "The row states no name."),
        meaning=Omitted,
    )
    chebi: Field[str] = field(
        definition=_text(
            "The CHEBI identifier the row carries.",
            "The row carries no CHEBI identifier.",
        ),
        meaning=Omitted,
    )
    lipid_maps: Field[str] = field(
        name="lipid_maps",
        definition=_text(
            "The LIPID MAPS identifier the row carries.",
            "The row carries no LIPID MAPS identifier.",
        ),
        meaning=Omitted,
    )
    hmdb: Field[str] = field(
        definition=_text(
            "The HMDB identifier the row carries.",
            "The row carries no HMDB identifier.",
        ),
        meaning=Omitted,
    )
    inchi_key: Field[str] = field(
        name="inchi_key_ph7_3",
        definition=_text(
            "The InChI key the row carries, prefixed as the resource writes it.",
            "The row carries no InChI key.",
        ),
        meaning=Omitted,
    )
