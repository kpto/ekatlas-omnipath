"""The ligand-receptor rows, as the R data file states them."""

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

from project.asset.talklr import Talklr


class TalklrPairs(SourceRelation[Talklr]):
    options = SourceRelationOptions(
        name="talklr_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per ligand and receptor the resource states",
                identity=("ligand_approvedsymbol", "receptor_approvedsymbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ligand-receptor pairs the resource states, one row per "
                    "ligand and receptor.",
                    limitations=(
                        Limitation(
                            "A row is the resource's own pairing; it states no "
                            "direction, no effect and no cell type."
                        ),
                    ),
                ),
            ),
        ),
    )

    # The data frame's columns are named in the file; these are the two the graph
    # reads, matched by the declared name the decoder normalises.
    ligand_approvedsymbol: Field[str] = field(
        definition=FieldDefinition(
            "The ligand's approved symbol as the resource writes it.",
            null_meaning="The resource states no ligand.",
        ),
        meaning=Omitted,
    )
    receptor_approvedsymbol: Field[str] = field(
        definition=FieldDefinition(
            "The receptor's approved symbol as the resource writes it.",
            null_meaning="The resource states no receptor.",
        ),
        meaning=Omitted,
    )
