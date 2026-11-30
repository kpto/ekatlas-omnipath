"""Project each identity link onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
)

from project.relation.derived.molecule_identity.relation import MoleculeIdentity


links = MoleculeIdentity.row_source()


class SourceKeyRows(Stage(links)):
    options = StageOptions(
        name="source_key_rows",
        definition=Definition(
            grain="one row per molecule key and canonical key, naming the source key",
            identity=("source_symbol", "canonical_symbol"),
        ),
    )

    source_symbol = computed_field(links.shape.source_symbol, meaning=Omitted)
    canonical_symbol = computed_field(links.shape.canonical_symbol, meaning=Omitted)
    symbol = computed_field(links.shape.source_symbol, meaning=Omitted)
    namespace = computed_field(
        links.shape.source_symbol.before_separator(":"), meaning=Omitted
    )


class CanonicalKeyRows(Stage(links)):
    options = StageOptions(
        name="canonical_key_rows",
        definition=Definition(
            grain="one row per molecule key and canonical key, naming the canonical key",
            identity=("source_symbol", "canonical_symbol"),
        ),
    )

    source_symbol = computed_field(links.shape.source_symbol, meaning=Omitted)
    canonical_symbol = computed_field(links.shape.canonical_symbol, meaning=Omitted)
    symbol = computed_field(links.shape.canonical_symbol, meaning=Omitted)
    namespace = computed_field(
        links.shape.canonical_symbol.before_separator(":"), meaning=Omitted
    )
