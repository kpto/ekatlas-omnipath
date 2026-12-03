"""The drug-target pairs, one row per drug and gene."""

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
    value_expression,
)

from project.expression.regex_capture import regex_capture
from project.relation.derived.cancerdrugs_targets._stage import (
    CancerdrugsMemberRows,
)


members = CancerdrugsMemberRows.row_source()


class CancerdrugsKey(Shape):
    drug_key: Selection[str]
    target_key: Selection[str]
    drug_name: Selection[str]


# A target cell entry that is not a gene symbol (a protein name or a family)
# matches no pattern and contributes no row, because group_by drops null keys.
pairs = members.group_by(
    keys=CancerdrugsKey,
    by=lambda row: {
        "drug_key": row.drug_key,
        "target_key": value_expression("HGNC:").append(
            regex_capture(
                row.target_token,
                value_expression("^\\s*([A-Za-z0-9][A-Za-z0-9_.-]*)\\s*$"),
            )
        ),
        "drug_name": row.drug_name,
    },
)

pair_key = pairs.shape.by


class CancerdrugsTargets(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="cancerdrugs_targets",
        contract=Contract(
            definition=Definition(
                grain="one row per drug and target gene",
                identity=("drug_key", "target_key"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the drug-target pairs the resource states, one row per drug "
                    "and gene, so a consumer can follow a drug to what it acts on.",
                    limitations=(
                        Limitation(
                            "The resource states a target list per drug and no action "
                            "and no potency; the graph reads the pair only."
                        ),
                        Limitation(
                            "A target cell entry that is not a gene symbol (a protein "
                            "name or a family) contributes no row."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one drug and one gene it targets."),
                ),
            ),
        ),
    )

    drug_key = computed_field(
        pair_key.extract(lambda key: key.drug_key),
        definition=FieldDefinition("The drug's identifier, with its system."),
        meaning=Omitted,
    )
    target_key = computed_field(
        pair_key.extract(lambda key: key.target_key),
        definition=FieldDefinition("The target's gene symbol, with its system."),
        meaning=Omitted,
    )
    drug_name = computed_field(
        pair_key.extract(lambda key: key.drug_name),
        definition=FieldDefinition(
            "The drug's name as the resource writes it.",
            null_meaning="The resource states no name.",
        ),
        meaning=Omitted,
    )
