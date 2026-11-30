"""The domain rows, as the table states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.pfam_pdb import PfamPdb


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PfamDomainRows(SourceRelation[PfamPdb]):
    options = SourceRelationOptions(
        name="domain_rows",
        contract=Contract(
            definition=Definition(
                grain="one row per structure chain and domain region",
                identity=("pdb", "chain", "pfam_accession", "uniprot_accession", "unp_start"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the domain rows the table states, one row per structure chain "
                    "and domain region.",
                    limitations=(Limitation("A row states no evidence code."),),
                ),
            ),
        ),
    )

    pdb: Field[str] = field(definition=_text("The structure identifier.", "The row states none."), meaning=Omitted)
    chain: Field[str] = field(definition=_text("The chain identifier.", "The row states none."), meaning=Omitted)
    pfam_accession: Field[str] = field(definition=_text("The domain's accession.", "The row states none."), meaning=Omitted)
    pfam_name: Field[str] = field(definition=_text("The domain's name.", "The row states none."), meaning=Omitted)
    uniprot_accession: Field[str] = field(definition=_text("The protein accession.", "The row states none."), meaning=Omitted)
    unp_start: Field[str] = field(definition=_text("The region's first position.", "The row states none."), meaning=Omitted)
    unp_end: Field[str] = field(definition=_text("The region's last position.", "The row states none."), meaning=Omitted)
