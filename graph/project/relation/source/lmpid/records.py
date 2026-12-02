"""The domain-motif records, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.lmpid import Lmpid


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class LmpidRecords(SourceRelation[Lmpid]):
    options = SourceRelationOptions(
        name="lmpid_records",
        contract=Contract(
            definition=Definition(
                grain="one row per domain-motif interaction record",
                identity=("bait", "prey", "motif", "position"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the domain-motif interactions the resource curates, one row "
                    "per record, with the two accessions and the motif.",
                    limitations=(
                        Limitation(
                            "A record states no direction of action, only the two "
                            "proteins and the motif between them."
                        ),
                    ),
                ),
            ),
        ),
    )

    bait: Field[str] = field(
        definition=_text(
            "The bait protein's accession.",
            "The record states no bait.",
        ),
        meaning=Omitted,
    )
    prey: Field[str] = field(
        definition=_text(
            "The prey protein's accession.",
            "The record states no prey.",
        ),
        meaning=Omitted,
    )
    motif: Field[str] = field(
        definition=_text(
            "The motif the interaction rests on.",
            "The record states no motif.",
        ),
        meaning=Omitted,
    )
    position: Field[str] = field(
        definition=_text(
            "The motif's position in the prey protein.",
            "The record states no position.",
        ),
        meaning=Omitted,
    )
    domain: Field[str] = field(
        definition=_text(
            "The interacting domain the bait states.",
            "The record states no domain.",
        ),
        meaning=Omitted,
    )
    references: Field[str] = field(
        definition=_text(
            "The publications the record cites.",
            "The record cites no publication.",
        ),
        meaning=Omitted,
    )
