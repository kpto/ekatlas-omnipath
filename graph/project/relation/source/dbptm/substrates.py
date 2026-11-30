"""The enzyme-substrate rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.dbptm import Dbptm


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class DbptmSubstrates(SourceRelation[Dbptm]):
    options = SourceRelationOptions(
        name="enzyme_substrates",
        contract=Contract(
            definition=Definition(
                grain="one row per enzyme, substrate, residue and modification",
                identity=("kinase", "substrate", "resnum", "typ"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the enzyme-substrate rows the resource states, one row per "
                    "enzyme, substrate, residue and modification.",
                    limitations=(Limitation("A row cites references the graph does not read."),),
                ),
            ),
        ),
    )

    substrate: Field[str] = field(
        definition=_text("The substrate's accession.", "The row states none."), meaning=Omitted
    )
    kinase: Field[str] = field(
        definition=_text("The enzyme's gene symbol.", "The row states none."), meaning=Omitted
    )
    resnum: Field[str] = field(
        definition=_text("The residue's position.", "The row states none."), meaning=Omitted
    )
    resaa: Field[str] = field(
        definition=_text("The residue's letter.", "The row states none."), meaning=Omitted
    )
    typ: Field[str] = field(
        definition=_text("The modification's type.", "The row states none."), meaning=Omitted
    )
    source: Field[str] = field(
        definition=_text("The source the row states.", "The row states none."), meaning=Omitted
    )
