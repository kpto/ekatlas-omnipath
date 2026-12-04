"""The structure-instance rows, as the flat file states them."""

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

from project.asset.three_did_ddi import ThreeDidDdi


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class DdiStructures(SourceRelation[ThreeDidDdi]):
    options = SourceRelationOptions(
        name="ddi_structures",
        contract=Contract(
            definition=Definition(
                grain="one row per structure instance the file states",
                identity=("pdb", "chain_a", "range_a", "chain_b", "range_b"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the structure instances the file states, one row per "
                    "structure and chain pair, with the domain pair it mediates and the "
                    "score.",
                    limitations=(
                        Limitation(
                            "The file states the chains by the author's identifiers and "
                            "no protein; a relation resolves each chain."
                        ),
                    ),
                ),
            ),
        ),
    )

    pdb: Field[str] = field(
        definition=_text(
            "The structure's identifier as the file writes it.",
            "The row states no structure.",
        ),
        meaning=Omitted,
    )
    chain_a: Field[str] = field(
        definition=_text(
            "The first chain's identifier.",
            "The row states no first chain.",
        ),
        meaning=Omitted,
    )
    range_a: Field[str] = field(
        definition=_text(
            "The first chain's residue range.",
            "The row states no first range.",
        ),
        meaning=Omitted,
    )
    chain_b: Field[str] = field(
        definition=_text(
            "The second chain's identifier.",
            "The row states no second chain.",
        ),
        meaning=Omitted,
    )
    range_b: Field[str] = field(
        definition=_text(
            "The second chain's residue range.",
            "The row states no second range.",
        ),
        meaning=Omitted,
    )
    domain_a: Field[str] = field(
        definition=_text(
            "The first domain family's name.",
            "The row states no first domain.",
        ),
        meaning=Omitted,
    )
    domain_b: Field[str] = field(
        definition=_text(
            "The second domain family's name.",
            "The row states no second domain.",
        ),
        meaning=Omitted,
    )
    pfam_a: Field[str] = field(
        definition=_text(
            "The first domain family's accession.",
            "The row states no first domain.",
        ),
        meaning=Omitted,
    )
    pfam_b: Field[str] = field(
        definition=_text(
            "The second domain family's accession.",
            "The row states no second domain.",
        ),
        meaning=Omitted,
    )
    score: Field[str] = field(
        definition=_text(
            "The score the file states for the instance.",
            "The row states no score.",
        ),
        meaning=Omitted,
    )
