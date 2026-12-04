"""The domain-region rows, as the table states them."""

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

from project.asset.pfam_up import PfamUp


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PfamRegions(SourceRelation[PfamUp]):
    options = SourceRelationOptions(
        name="pfam_regions",
        contract=Contract(
            definition=Definition(
                grain="one row per matched sequence and family region",
                identity=("pfamseq_acc", "pfama_acc", "seq_start", "seq_end"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the domain regions the table states, one row per sequence and "
                    "family region.",
                    limitations=(
                        Limitation(
                            "The table states a sequence accession the graph resolves "
                            "onto the proteins it names and leaves the rest."
                        ),
                    ),
                ),
            ),
        ),
    )

    pfamseq_acc: Field[str] = field(
        definition=_text(
            "The sequence's accession.",
            "The row states no sequence.",
        ),
        meaning=Omitted,
    )
    pfama_acc: Field[str] = field(
        definition=_text(
            "The family's accession.",
            "The row states no family.",
        ),
        meaning=Omitted,
    )
    seq_start: Field[str] = field(
        definition=_text(
            "The region's first residue.",
            "The row states no start.",
        ),
        meaning=Omitted,
    )
    seq_end: Field[str] = field(
        definition=_text(
            "The region's last residue.",
            "The row states no end.",
        ),
        meaning=Omitted,
    )
