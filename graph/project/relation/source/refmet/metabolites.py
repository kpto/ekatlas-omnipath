"""The reference metabolite rows, as the list states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.refmet import Refmet


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class RefmetMetabolites(SourceRelation[Refmet]):
    options = SourceRelationOptions(
        name="refmet_metabolites",
        contract=Contract(
            definition=Definition(
                grain="one row per reference metabolite",
                identity=("refmet_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the identifiers the list states for each metabolite, one row "
                    "per metabolite.",
                    limitations=(
                        Limitation(
                            "A row states a system only where the list records one."
                        ),
                    ),
                ),
            ),
        ),
    )

    refmet_id: Field[str] = field(
        name="refmet_id",
        definition=_text("The reference list's own metabolite identifier.", "The row states none."),
        meaning=Omitted,
    )
    hmdb_id: Field[str] = field(
        name="hmdb_id",
        definition=_text("The metabolite's identifier in the human metabolome system.", "The row states none."),
        meaning=Omitted,
    )
    chebi_id: Field[str] = field(
        name="chebi_id",
        definition=_text("The metabolite's chemical-entity identifier.", "The row states none."),
        meaning=Omitted,
    )
    kegg_id: Field[str] = field(
        name="kegg_id",
        definition=_text("The metabolite's identifier in the pathway system.", "The row states none."),
        meaning=Omitted,
    )
    lipidmaps_id: Field[str] = field(
        name="lipidmaps_id",
        definition=_text("The metabolite's lipid identifier.", "The row states none."),
        meaning=Omitted,
    )
    pubchem_cid: Field[str] = field(
        name="pubchem_cid",
        definition=_text("The metabolite's compound identifier.", "The row states none."),
        meaning=Omitted,
    )
    inchi_key: Field[str] = field(
        name="inchi_key",
        definition=_text("The metabolite's structure key.", "The row states none."),
        meaning=Omitted,
    )
