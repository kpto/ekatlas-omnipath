"""The binding-site rows, as the files state them."""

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

from project.asset.pazar import Pazar


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PazarSiteRows(SourceRelation[Pazar]):
    options = SourceRelationOptions(
        name="pazar_tf_targets",
        contract=Contract(
            definition=Definition(
                grain="one row per binding site and reference",
                identity=("tf_protein", "target_ensembl", "start", "end", "references"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the binding sites the resource records, one row per site "
                    "with the factors, positions, dataset, assay and references the "
                    "files state.",
                    limitations=(
                        Limitation(
                            "The files state no header; the twelve fields are fixed by "
                            "their position in the row."
                        ),
                    ),
                ),
            ),
        ),
    )

    tf_id: Field[str] = field(
        definition=_text(
            "The factor's resource identifier, from the first column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    tf_transcript: Field[str] = field(
        definition=_text(
            "The factor's transcript identifier, from the second column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    tf_protein: Field[str] = field(
        definition=_text(
            "The factor's protein-name stub, from the third column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    target_gene_id: Field[str] = field(
        definition=_text(
            "The target gene's resource identifier, from the fourth column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    target_ensembl: Field[str] = field(
        definition=_text(
            "The target gene's Ensembl gene identifier, from the fifth column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    chromosome: Field[str] = field(
        definition=_text(
            "The chromosome the site is stated on, from the sixth column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    start: Field[str] = field(
        definition=_text(
            "The site's first position, from the seventh column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    end: Field[str] = field(
        definition=_text(
            "The site's last position, from the eighth column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    organism: Field[str] = field(
        definition=_text(
            "The organism the row is stated for, from the ninth column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    dataset: Field[str] = field(
        definition=_text(
            "The dataset the row belongs to, from the tenth column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    references: Field[str] = field(
        definition=_text(
            "The publication identifiers the row cites, from the eleventh column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    assay: Field[str] = field(
        definition=_text(
            "The assay the row records, from the twelfth column.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
