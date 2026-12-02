"""The modification-site rows, as the file states them."""

from ekatlas import (
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.iptmnet import Iptmnet


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class IptmnetSites(SourceRelation[Iptmnet]):
    options = SourceRelationOptions(
        name="iptmnet_sites",
        contract=Contract(
            definition=Definition(
                grain="one row per site, collected source and publication",
                identity=("accession", "residue", "modification_type", "source_identifier"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the modification sites the resource states for human "
                    "proteins, one row per site and collected source.",
                    limitations=(
                        Limitation(
                            "The file states no header; the ten fields are fixed by "
                            "their position in the row."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The file states no header, so the ten fields are fixed by position.
    modification_type: Field[str] = field(
        definition=_text(
            "The kind of modification, from the first column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    collected_source: Field[str] = field(
        definition=_text(
            "The database the row was collected from, from the second column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    accession: Field[str] = field(
        definition=_text(
            "The protein's accession, from the third column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    gene_symbol: Field[str] = field(
        definition=_text(
            "The protein's gene symbol, from the fourth column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    organism: Field[str] = field(
        definition=_text(
            "The organism the row is stated for, from the fifth column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    residue: Field[str] = field(
        definition=_text(
            "The modified residue and its position, from the sixth column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    enzyme_term: Field[str] = field(
        definition=_text(
            "The modifying enzyme as a protein ontology term where the row states one, from the seventh column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    not_stated: Field[str] = field(
        definition=_text(
            "A column the file leaves empty on the rows read.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    source_identifier: Field[str] = field(
        definition=_text(
            "The collected source's own identifier, from the ninth column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The publication identifier, from the tenth column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
