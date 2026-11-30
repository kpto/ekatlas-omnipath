"""The SIGNOR action rows, as the file states them."""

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

from project.asset.signor import Signor


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class SignorActions(SourceRelation[Signor]):
    options = SourceRelationOptions(
        name="actions",
        contract=Contract(
            definition=Definition(
                grain="one row per causal action the source asserts",
                identity=("signor_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the causal actions the curated resource asserts, one row "
                    "per action, with the source's own effect, mechanism, reference "
                    "and the cell and tissue the curators recorded.",
                    limitations=(
                        Limitation(
                            "A row is one curator's reading of one publication; it is "
                            "not a measurement and carries no strength of evidence "
                            "beyond the source's own score."
                        ),
                    ),
                ),
            ),
        ),
    )

    entitya: Field[str] = field(
        definition=_text(
            "The name the source writes for the acting molecule.",
            "The source names no acting molecule.",
        ),
        meaning=Omitted,
    )
    typea: Field[str] = field(
        definition=_text(
            "The kind of molecule the source states for the acting side.",
            "The source states no kind.",
        ),
        meaning=Omitted,
    )
    ida: Field[str] = field(
        definition=_text(
            "The accession the source states for the acting molecule.",
            "The source states no accession.",
        ),
        meaning=Omitted,
    )
    databasea: Field[str] = field(
        definition=_text(
            "The accession system the acting molecule's accession belongs to.",
            "The source states no system.",
        ),
        meaning=Omitted,
    )
    entityb: Field[str] = field(
        definition=_text(
            "The name the source writes for the acted-on molecule.",
            "The source names no acted-on molecule.",
        ),
        meaning=Omitted,
    )
    typeb: Field[str] = field(
        definition=_text(
            "The kind of molecule the source states for the acted-on side.",
            "The source states no kind.",
        ),
        meaning=Omitted,
    )
    idb: Field[str] = field(
        definition=_text(
            "The accession the source states for the acted-on molecule.",
            "The source states no accession.",
        ),
        meaning=Omitted,
    )
    databaseb: Field[str] = field(
        definition=_text(
            "The accession system the acted-on molecule's accession belongs to.",
            "The source states no system.",
        ),
        meaning=Omitted,
    )
    effect: Field[str] = field(
        definition=_text(
            "The effect the source states for the action.",
            "The source states no effect.",
        ),
        meaning=Omitted,
    )
    mechanism: Field[str] = field(
        definition=_text(
            "The mechanism the source states for the action.",
            "The source states no mechanism.",
        ),
        meaning=Omitted,
    )
    residue: Field[str] = field(
        definition=_text(
            "The residue the source states when the mechanism modifies one.",
            "The source states no residue.",
        ),
        meaning=Omitted,
    )
    sequence: Field[str] = field(
        definition=_text(
            "The sequence context the source states around a modified residue.",
            "The source states no sequence.",
        ),
        meaning=Omitted,
    )
    tax_id: Field[str] = field(
        definition=_text(
            "The organism the source states for the action.",
            "The source states no organism.",
        ),
        meaning=Omitted,
    )
    cell_data: Field[str] = field(
        definition=_text(
            "The cell the curators recorded for the experiment.",
            "The curators recorded no cell.",
        ),
        meaning=Omitted,
    )
    tissue_data: Field[str] = field(
        definition=_text(
            "The tissue the curators recorded for the experiment.",
            "The curators recorded no tissue.",
        ),
        meaning=Omitted,
    )
    modulator_complex: Field[str] = field(
        definition=_text(
            "The complex the source states as modulator.",
            "The source states no modulator complex.",
        ),
        meaning=Omitted,
    )
    target_complex: Field[str] = field(
        definition=_text(
            "The complex the source states as target.",
            "The source states no target complex.",
        ),
        meaning=Omitted,
    )
    modificationa: Field[str] = field(
        definition=_text(
            "The modification the source states for the acting molecule.",
            "The source states no modification.",
        ),
        meaning=Omitted,
    )
    modaseq: Field[str] = field(
        definition=_text(
            "The acting molecule's modification sequence context.",
            "The source states none.",
        ),
        meaning=Omitted,
    )
    modificationb: Field[str] = field(
        definition=_text(
            "The modification the source states for the acted-on molecule.",
            "The source states no modification.",
        ),
        meaning=Omitted,
    )
    modbseq: Field[str] = field(
        definition=_text(
            "The acted-on molecule's modification sequence context.",
            "The source states none.",
        ),
        meaning=Omitted,
    )
    pmid: Field[str] = field(
        definition=_text(
            "The literature identifier the source states for the action.",
            "The source gives no reference.",
        ),
        meaning=Omitted,
    )
    direct: Field[str] = field(
        definition=_text(
            "Whether the source states the action as direct.",
            "The source states no directness.",
        ),
        meaning=Omitted,
    )
    notes: Field[str] = field(
        definition=_text(
            "The curators' note on the action.",
            "The curators wrote no note.",
        ),
        meaning=Omitted,
    )
    annotator: Field[str] = field(
        definition=_text(
            "The curator who recorded the action.",
            "The source names no curator.",
        ),
        meaning=Omitted,
    )
    sentence: Field[str] = field(
        definition=_text(
            "The sentence from which the curators read the action.",
            "The source gives no sentence.",
        ),
        meaning=Omitted,
    )
    score: Field[str] = field(
        definition=_text(
            "The source's own score for the action.",
            "The source states no score.",
        ),
        meaning=Omitted,
    )
    signor_id: Field[str] = field(
        definition=_text(
            "The source's own identifier for the action.",
            "The source states no identifier.",
        ),
        meaning=Omitted,
    )
