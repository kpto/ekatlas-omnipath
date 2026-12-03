"""The drug interaction rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.twosides import Twosides


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class TwosidesInteractions(SourceRelation[Twosides]):
    options = SourceRelationOptions(
        name="twosides_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per reported drug pair and adverse event",
                identity=("drug_1_rxnorn_id", "drug_2_rxnorm_id", "condition_meddra_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the drug pairs the file reports, one row per pair with each "
                    "drug's identifier and name.",
                    limitations=(
                        Limitation(
                            "The file states each pair once per adverse event; the graph "
                            "reads the pair and leaves the event and the statistic."
                        ),
                    ),
                ),
            ),
        ),
    )

    drug_1_rxnorm_id: Field[str] = field(
        name="drug_1_rxnorn_id",
        definition=_text(
            "The first drug's identifier, from the file's own header spelling.",
            "The row states no first drug.",
        ),
        meaning=Omitted,
    )
    drug_1_concept_name: Field[str] = field(
        definition=_text(
            "The first drug's name.",
            "The row states no first name.",
        ),
        meaning=Omitted,
    )
    drug_2_rxnorm_id: Field[str] = field(
        definition=_text(
            "The second drug's identifier.",
            "The row states no second drug.",
        ),
        meaning=Omitted,
    )
    drug_2_concept_name: Field[str] = field(
        definition=_text(
            "The second drug's name.",
            "The row states no second name.",
        ),
        meaning=Omitted,
    )
    condition_meddra_id: Field[str] = field(
        definition=_text(
            "The adverse event's vocabulary identifier.",
            "The row states no event.",
        ),
        meaning=Omitted,
    )
    condition_concept_name: Field[str] = field(
        definition=_text(
            "The adverse event's name.",
            "The row states no event name.",
        ),
        meaning=Omitted,
    )
