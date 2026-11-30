"""The reported side-effect rows, as the resource states them."""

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

from project.asset.offsides import Offsides


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class OffsidesEffects(SourceRelation[Offsides]):
    options = SourceRelationOptions(
        name="reported_effects",
        contract=Contract(
            definition=Definition(
                grain="one row per drug and event pair with its statistics",
                identity=("drug_rxnorn_id", "condition_meddra_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the drug and event pairs the resource scores, one row per "
                    "pair, with the counts and score it states.",
                    limitations=(
                        Limitation(
                            "A row is a statistic computed from reports, not an "
                            "observation of a patient."
                        ),
                    ),
                ),
            ),
        ),
    )

    drug_rxnorn_id: Field[str] = field(
        definition=_text(
            "The drug's identifier in the resource.",
            "The row states no drug identifier.",
        ),
        meaning=Omitted,
    )
    drug_concept_name: Field[str] = field(
        definition=_text(
            "The drug's name.",
            "The row states no drug name.",
        ),
        meaning=Omitted,
    )
    condition_meddra_id: Field[str] = field(
        definition=_text(
            "The event's numeric vocabulary code.",
            "The row states no event code.",
        ),
        meaning=Omitted,
    )
    condition_concept_name: Field[str] = field(
        definition=_text(
            "The event's name.",
            "The row states no event name.",
        ),
        meaning=Omitted,
    )
    a: Field[str] = field(
        definition=_text(
            "The first contingency count the resource states.",
            "The row states no count.",
        ),
        meaning=Omitted,
    )
    b: Field[str] = field(
        definition=_text(
            "The second contingency count.",
            "The row states no count.",
        ),
        meaning=Omitted,
    )
    c: Field[str] = field(
        definition=_text(
            "The third contingency count.",
            "The row states no count.",
        ),
        meaning=Omitted,
    )
    d: Field[str] = field(
        definition=_text(
            "The fourth contingency count.",
            "The row states no count.",
        ),
        meaning=Omitted,
    )
    prr: Field[str] = field(
        definition=_text(
            "The disproportionality score the resource computes.",
            "The row states no score.",
        ),
        meaning=Omitted,
    )
    prr_error: Field[str] = field(
        definition=_text(
            "The error the resource states for the score.",
            "The row states no error.",
        ),
        meaning=Omitted,
    )
    mean_reporting_frequency: Field[str] = field(
        definition=_text(
            "The mean reporting frequency the resource states.",
            "The row states no frequency.",
        ),
        meaning=Omitted,
    )
