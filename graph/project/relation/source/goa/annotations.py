"""The function annotation rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.goa import Goa


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class GoaAnnotations(SourceRelation[Goa]):
    options = SourceRelationOptions(
        name="goa_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per protein, term and evidence",
                identity=("accession", "go_id", "evidence", "reference"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the annotation rows the file states, one row per protein, term "
                    "and evidence.",
                    limitations=(Limitation("A row cites evidence the graph does not read."),),
                ),
            ),
        ),
    )

    # The file states no header, so the fields are fixed by position.
    db: Field[str] = field(definition=_text("The database of the annotated entity.", "The row states none."), meaning=Omitted)
    accession: Field[str] = field(definition=_text("The protein's accession.", "The row states none."), meaning=Omitted)
    symbol: Field[str] = field(definition=_text("The protein's symbol.", "The row states none."), meaning=Omitted)
    qualifier: Field[str] = field(definition=_text("The qualifier the row states.", "The row states none."), meaning=Omitted)
    go_id: Field[str] = field(definition=_text("The term's identifier.", "The row states none."), meaning=Omitted)
    reference: Field[str] = field(definition=_text("The reference the row cites.", "The row cites none."), meaning=Omitted)
    evidence: Field[str] = field(definition=_text("The evidence code.", "The row states none."), meaning=Omitted)
    with_from: Field[str] = field(definition=_text("The entity the inference rests on.", "The row states none."), meaning=Omitted)
    aspect: Field[str] = field(definition=_text("The ontology aspect the row states.", "The row states none."), meaning=Omitted)
    object_name: Field[str] = field(definition=_text("The protein's name.", "The row states none."), meaning=Omitted)
    synonyms: Field[str] = field(definition=_text("The protein's synonyms.", "The row states none."), meaning=Omitted)
    object_type: Field[str] = field(definition=_text("The kind of entity annotated.", "The row states none."), meaning=Omitted)
    taxon: Field[str] = field(definition=_text("The taxon the row states.", "The row states none."), meaning=Omitted)
    date: Field[str] = field(definition=_text("The date the row states.", "The row states none."), meaning=Omitted)
    assigned_by: Field[str] = field(definition=_text("The group that assigned the annotation.", "The row states none."), meaning=Omitted)
    extension: Field[str] = field(definition=_text("The annotation's extension.", "The row states none."), meaning=Omitted)
    product_form: Field[str] = field(definition=_text("The protein form identifier.", "The row states none."), meaning=Omitted)
