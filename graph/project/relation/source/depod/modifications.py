"""The phosphatase-substrate rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.depod import Depod


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PhosphataseSubstrates(SourceRelation[Depod]):
    options = SourceRelationOptions(
        name="phosphatase_substrates",
        contract=Contract(
            definition=Definition(
                grain="one row per phosphatase, substrate and site",
                identity=("phosphatase", "substrate", "dephosphorylation_site", "pubmed_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the phosphatase-substrate rows the resource states, one row per "
                    "enzyme, substrate and site.",
                    limitations=(Limitation("A row cites references the graph does not read."),),
                ),
            ),
        ),
    )

    phosphatase: Field[str] = field(
        definition=_text("The phosphatase's gene symbol.", "The row states no phosphatase."),
        meaning=Omitted,
    )
    substrate: Field[str] = field(
        definition=_text("The substrate's gene symbol.", "The row states no substrate."),
        meaning=Omitted,
    )
    substrate_type: Field[str] = field(
        definition=_text(
            "The kind of substrate the row states.",
            "The row states no substrate kind.",
        ),
        meaning=Omitted,
    )
    substrate_source_organism: Field[str] = field(
        definition=_text("The organism the substrate belongs to.", "The row states none."),
        meaning=Omitted,
    )
    dephosphorylation_site: Field[str] = field(
        definition=_text("The site the resource states.", "The row states no site."),
        meaning=Omitted,
    )
    bioassay_type: Field[str] = field(
        definition=_text("The assay the row states.", "The row states no assay."),
        meaning=Omitted,
    )
    pubmed_id: Field[str] = field(
        definition=_text("The references the row cites.", "The row cites none."),
        meaning=Omitted,
    )
