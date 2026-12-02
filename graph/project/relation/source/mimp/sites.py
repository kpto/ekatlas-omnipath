"""The phosphorylation-site rows, as the file states them."""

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

from project.asset.mimp import Mimp


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class MimpSites(SourceRelation[Mimp]):
    options = SourceRelationOptions(
        name="mimp_sites",
        contract=Contract(
            definition=Definition(
                grain="one row per gene, position and attributed source list",
                identity=("gene", "position", "source"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the sites the resource reports, one row per gene, position "
                    "and attributed source list, with the kinases and the flanking "
                    "window it states.",
                    limitations=(
                        Limitation(
                            "A row's kinase field may name several kinases separated "
                            "by semicolons; the graph expands it in a relation."
                        ),
                    ),
                ),
            ),
        ),
    )

    gene: Field[str] = field(
        definition=_text(
            "The protein's gene symbol.",
            "The row states no gene.",
        ),
        meaning=Omitted,
    )
    gene_acc: Field[str] = field(
        definition=_text(
            "The protein's transcript identifier.",
            "The row states no transcript.",
        ),
        meaning=Omitted,
    )
    kinase: Field[str] = field(
        definition=_text(
            "The kinase names the row reports, one or more separated by semicolons.",
            "The row names no kinase.",
        ),
        meaning=Omitted,
    )
    position: Field[str] = field(
        definition=_text(
            "The modified residue's position in the protein.",
            "The row states no position.",
        ),
        meaning=Omitted,
    )
    flank: Field[str] = field(
        definition=_text(
            "The window of residues around the site, with the modified residue in "
            "the middle.",
            "The row states no window.",
        ),
        meaning=Omitted,
    )
    npmid: Field[str] = field(
        definition=_text(
            "The number of publications the row's source records.",
            "The row states none.",
        ),
        meaning=Omitted,
    )
    source: Field[str] = field(
        definition=_text(
            "The databases the row is attributed to.",
            "The row attributes no database.",
        ),
        meaning=Omitted,
    )
