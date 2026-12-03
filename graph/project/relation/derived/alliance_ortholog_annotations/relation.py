"""Each human gene and one ortholog the alliance states, one row per pair."""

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
    Selection,
    Shape,
    computed_field,
)
from ekatlas.distribution.languages.data import RowSource

from project.relation.derived.alliance_ortholog_annotations._stage import (
    AllianceHumanFirstRows,
    AllianceHumanSecondRows,
)


# The two stages name the human gene whichever side states it, and publish the
# same fields, so their rows stack under one shape.
orthologs = AllianceHumanFirstRows.row_source().union(
    cast(
        RowSource[AllianceHumanFirstRows],
        AllianceHumanSecondRows.row_source(),
    )
)


class AllianceOrthologKey(Shape):
    symbol: Selection[str]
    ortholog: Selection[str]
    ortholog_species: Selection[str]


pairs = orthologs.group_by(
    keys=AllianceOrthologKey,
    by=lambda row: {
        "symbol": row.symbol,
        "ortholog": row.ortholog,
        "ortholog_species": row.ortholog_species,
    },
)

pair_key = pairs.shape.by


class AllianceOrthologAnnotations(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="alliance_ortholog_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per human gene and ortholog the alliance states",
                identity=("symbol", "ortholog", "ortholog_species"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the human genes and the orthologs the alliance states for "
                    "them, one row per pair, so a consumer can follow a human gene to "
                    "its orthologs in the alliance's species.",
                    limitations=(
                        Limitation(
                            "The graph reads a pair only where one gene is human; a pair "
                            "between two other species names no molecule the graph holds."
                        ),
                        Limitation(
                            "An ortholog is a different gene in another species, not an "
                            "identity, so the pair is carried as an annotation and not "
                            "as an identity link."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one human gene and one ortholog the alliance states."
                    ),
                ),
            ),
        ),
    )

    symbol = computed_field(
        pair_key.extract(lambda key: key.symbol),
        definition=FieldDefinition("The human gene's symbol."),
        meaning=Omitted,
    )
    ortholog = computed_field(
        pair_key.extract(lambda key: key.ortholog),
        definition=FieldDefinition("The ortholog's symbol."),
        meaning=Omitted,
    )
    ortholog_species = computed_field(
        pair_key.extract(lambda key: key.ortholog_species),
        definition=FieldDefinition("The ortholog's species."),
        meaning=Omitted,
    )
