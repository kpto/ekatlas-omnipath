"""Every interaction a source asserts, on one neutral shape."""

from typing import cast

from ekatlas import (
    Claim,
    Contract,
    Definition,
    DerivedRelation,
    DerivedRelationOptions,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    computed_field,
)
from ekatlas.distribution.languages.data import RowSource

from project.relation.derived.interaction_assertions._rows import (
    AdhesomeAssertionRows,
    BiogridAssertionRows,
    DipAssertionRows,
    DominoAssertionRows,
    HprdAssertionRows,
    IntactAssertionRows,
    LiteratureAssertionRows,
    MatrixAssertionRows,
    Nrf2omeAssertionRows,
    PathwayCommonsAssertionRows,
    ScconnectAssertionRows,
    ScreenAssertionRows,
    SignalinkAssertionRows,
    SignallingAssertionRows,
    SpikeAssertionRows,
    StringAssertionRows,
    StructureAssertionRows,
)


# The two source stages publish the same four fields with the same types, so
# their rows stack; the cast states that one shared read contract.
rows = (
    BiogridAssertionRows.row_source()
    .union(
        cast(
            RowSource[BiogridAssertionRows],
            PathwayCommonsAssertionRows.row_source(),
        )
    )
    .union(
        cast(RowSource[BiogridAssertionRows], StructureAssertionRows.row_source())
    )
    .union(
        cast(RowSource[BiogridAssertionRows], LiteratureAssertionRows.row_source())
    )
    .union(cast(RowSource[BiogridAssertionRows], HprdAssertionRows.row_source()))
    .union(
        cast(RowSource[BiogridAssertionRows], SignallingAssertionRows.row_source())
    )
    .union(cast(RowSource[BiogridAssertionRows], ScreenAssertionRows.row_source()))
    .union(
        cast(RowSource[BiogridAssertionRows], MatrixAssertionRows.row_source())
    )
    .union(
        cast(RowSource[BiogridAssertionRows], IntactAssertionRows.row_source())
    )
    .union(cast(RowSource[BiogridAssertionRows], DipAssertionRows.row_source()))
    .union(cast(RowSource[BiogridAssertionRows], Nrf2omeAssertionRows.row_source()))
    .union(cast(RowSource[BiogridAssertionRows], SignalinkAssertionRows.row_source()))
    .union(cast(RowSource[BiogridAssertionRows], ScconnectAssertionRows.row_source()))
    .union(cast(RowSource[BiogridAssertionRows], SpikeAssertionRows.row_source()))
    .union(cast(RowSource[BiogridAssertionRows], AdhesomeAssertionRows.row_source()))
    .union(cast(RowSource[BiogridAssertionRows], StringAssertionRows.row_source()))
    .union(cast(RowSource[BiogridAssertionRows], DominoAssertionRows.row_source()))
    .distinct()
)


class InteractionAssertions(DerivedRelation(rows)):
    options = DerivedRelationOptions(
        name="interaction_assertions",
        contract=Contract(
            definition=Definition(
                grain="one row per pair and source that asserts it",
                identity=("left_key", "right_key", "asserted_by"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read every interaction assertion on one neutral shape, so the "
                    "sources that assert one pair can be counted against each other.",
                    limitations=(
                        Limitation(
                            "The pair is stated in the order the source writes it; the "
                            "consensus step treats the pair as unordered."
                        ),
                        Limitation(
                            "The sources do not share a reference or an experimental "
                            "system, so a row carries only the pair and the source."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one source's assertion of one pair."),
                ),
            ),
        ),
    )

    left_key = computed_field(
        rows.shape.left_key,
        definition=FieldDefinition("One gene of the pair, in the HGNC system."),
        meaning=Omitted,
    )
    right_key = computed_field(
        rows.shape.right_key,
        definition=FieldDefinition("The other gene of the pair, in the HGNC system."),
        meaning=Omitted,
    )
    asserted_by = computed_field(
        rows.shape.asserted_by,
        definition=FieldDefinition("The source that asserts the pair."),
        meaning=Omitted,
    )
