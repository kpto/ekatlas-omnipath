"""The drug cross-reference rows, as the resource states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.adrecs_drug_information import AdrecsDrugInformation


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class AdrecsDrugInformationRows(SourceRelation[AdrecsDrugInformation]):
    options = SourceRelationOptions(
        name="adrecs_drug_information",
        contract=Contract(
            definition=Definition(
                grain="one row per drug the resource states",
                identity=("drug_id",),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the drug rows the resource states, one row per drug, with the "
                    "identifiers it carries in other systems.",
                    limitations=(
                        Limitation(
                            "A cell without a value states that the resource carries no "
                            "identifier in that system.",
                        ),
                    ),
                ),
            ),
        ),
    )

    drug_id: Field[str] = field(
        name="drug_id",
        definition=_text(
            "The resource's own drug identifier.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    drug_name: Field[str] = field(
        name="drug_name",
        definition=_text(
            "The drug's name as the resource writes it.",
            "The row states no name.",
        ),
        meaning=Omitted,
    )
    drug_synonyms: Field[str] = field(
        name="drug_synonyms",
        definition=_text(
            "The drug's synonyms as the resource writes them.",
            "The row states no synonym.",
        ),
        meaning=Omitted,
    )
    drugbank_id: Field[str] = field(
        name="drugbank_id",
        definition=_text(
            "The drug's identifier in the DrugBank system.",
            "The resource carries no DrugBank identifier.",
        ),
        meaning=Omitted,
    )
    pubchem_id: Field[str] = field(
        name="pubchem_id",
        definition=_text(
            "The drug's identifier in the PubChem system.",
            "The resource carries no PubChem identifier.",
        ),
        meaning=Omitted,
    )
    mesh_id: Field[str] = field(
        name="mesh_id",
        definition=_text(
            "The drug's identifier in the MeSH system.",
            "The resource carries no MeSH identifier.",
        ),
        meaning=Omitted,
    )
    kegg_id: Field[str] = field(
        name="kegg_id",
        definition=_text(
            "The drug's identifier in the KEGG system.",
            "The resource carries no KEGG identifier.",
        ),
        meaning=Omitted,
    )
    ttd_id: Field[str] = field(
        name="ttd_id",
        definition=_text(
            "The drug's identifier in the TTD system.",
            "The resource carries no TTD identifier.",
        ),
        meaning=Omitted,
    )
