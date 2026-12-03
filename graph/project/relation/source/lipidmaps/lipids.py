"""The lipid records, as the structure database states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.lipidmaps import Lipidmaps


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class LipidmapsRows(SourceRelation[Lipidmaps]):
    options = SourceRelationOptions(
        name="lipidmaps_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per lipid record the file states",
                identity=("lm_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the lipid records the file states, one row per lipid with its "
                    "identifier and the cross-references it gives.",
                    limitations=(
                        Limitation(
                            "The file states the cross-references as data fields after a "
                            "structure block; the graph reads the named fields."
                        ),
                    ),
                ),
            ),
        ),
    )

    lm_id: Field[str] = field(
        definition=_text(
            "The lipid's identifier.",
            "The record states no identifier.",
        ),
        meaning=Omitted,
    )
    chebi_id: Field[str] = field(
        definition=_text(
            "The lipid's ChEBI identifier.",
            "The record states no ChEBI identifier.",
        ),
        meaning=Omitted,
    )
    pubchem_cid: Field[str] = field(
        definition=_text(
            "The lipid's PubChem identifier.",
            "The record states no PubChem identifier.",
        ),
        meaning=Omitted,
    )
    inchi_key: Field[str] = field(
        definition=_text(
            "The lipid's InChI key.",
            "The record states no InChI key.",
        ),
        meaning=Omitted,
    )
