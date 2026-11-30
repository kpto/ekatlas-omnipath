"""The gene-disease association rows, as the file states them."""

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

from project.asset.disgenet import Disgenet


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class DisgenetAssociations(SourceRelation[Disgenet]):
    options = SourceRelationOptions(
        name="gene_disease",
        contract=Contract(
            definition=Definition(
                grain="one row per gene, disease and asserting curation",
                identity=("geneid", "diseaseid", "source"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the disease associations the resource states for a gene, one "
                    "row per gene, disease and curation.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own scored association; the score "
                            "is the resource's, not the graph's."
                        ),
                    ),
                ),
            ),
        ),
    )

    geneid: Field[str] = field(
        definition=_text(
            "The gene identifier the source states.",
            "The source states no gene.",
        ),
        meaning=Omitted,
    )
    genesymbol: Field[str] = field(
        definition=_text(
            "The gene symbol the source states.",
            "The source states no symbol.",
        ),
        meaning=Omitted,
    )
    dsi: Field[float] = field(
        definition=FieldDefinition(
            "The source's disease specificity index for the gene.",
            null_meaning="The source states no index.",
        ),
        meaning=Omitted,
    )
    dpi: Field[float] = field(
        definition=FieldDefinition(
            "The source's disease pleiotropy index for the gene.",
            null_meaning="The source states no index.",
        ),
        meaning=Omitted,
    )
    diseaseid: Field[str] = field(
        definition=_text(
            "The identifier the source states for the disease.",
            "The source states no disease identifier.",
        ),
        meaning=Omitted,
    )
    diseasename: Field[str] = field(
        definition=_text(
            "The name the source states for the disease.",
            "The source states no disease name.",
        ),
        meaning=Omitted,
    )
    diseasetype: Field[str] = field(
        definition=_text(
            "The kind the source states for the disease.",
            "The source states no kind.",
        ),
        meaning=Omitted,
    )
    diseaseclass: Field[str] = field(
        definition=_text(
            "The classes the source joins for the disease.",
            "The source states no class.",
        ),
        meaning=Omitted,
    )
    diseasesemantictype: Field[str] = field(
        definition=_text(
            "The semantic type the source states for the disease.",
            "The source states none.",
        ),
        meaning=Omitted,
    )
    score: Field[float] = field(
        definition=FieldDefinition(
            "The source's own score for the association.",
            null_meaning="The source states no score.",
        ),
        meaning=Omitted,
    )
    ei: Field[str] = field(
        definition=_text(
            "The evidence index the source states for the association.",
            "The source states none.",
        ),
        meaning=Omitted,
    )
    yearinitial: Field[str] = field(
        definition=_text(
            "The first year the source records for the association.",
            "The source records none.",
        ),
        meaning=Omitted,
    )
    yearfinal: Field[str] = field(
        definition=_text(
            "The last year the source records for the association.",
            "The source records none.",
        ),
        meaning=Omitted,
    )
    nofpmids: Field[str] = field(
        definition=_text(
            "The number of references the source records.",
            "The source records none.",
        ),
        meaning=Omitted,
    )
    source: Field[str] = field(
        definition=_text(
            "The curation the row came from.",
            "The source names no curation.",
        ),
        meaning=Omitted,
    )
