"""Each reported pathway regulation whose regulator is a gene the graph names."""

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

from project.relation.derived.molecules.relation import Molecules
from project.relation.source.cpad.rows import CpadRows


rows = CpadRows.row_source()
genes = Molecules.row_source()


# The regulator is a name that may denote a gene, a drug or a microRNA; keeping
# only the regulators the graph already names as a gene leaves the genes and
# drops the rest.
joined = rows.join(
    genes,
    on=lambda row, gene: (
        value_expression("HGNC:").append(row.regulator.alter_rows().drop_null()),
        gene.symbol,
    ),
    how="inner",
)


class CpadRegulationKey(Shape):
    regulator: Selection[str]
    pathway: Selection[str]
    regulation_type: Selection[str]
    cancer: Selection[str]
    pmid: Selection[str]


regulations = joined.group_by(
    keys=CpadRegulationKey,
    by=lambda row: {
        "regulator": row.left.extract(lambda r: r.regulator).default_to(""),
        "pathway": row.left.extract(lambda r: r.pathway).default_to(""),
        "regulation_type": row.left.extract(
            lambda r: r.regulation_type
        ).default_to(""),
        "cancer": row.left.extract(lambda r: r.cancer).default_to(""),
        "pmid": row.left.extract(lambda r: r.pmid).default_to(""),
    },
)

regulation_key = regulations.shape.by


class CpadRegulations(DerivedRelation(regulations)):
    options = DerivedRelationOptions(
        name="cpad_regulations",
        contract=Contract(
            definition=Definition(
                grain="one row per gene, pathway, direction and cancer the resource states",
                identity=("regulator", "pathway", "regulation_type", "cancer", "pmid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the pathways a curated cancer resource reports a gene "
                    "affecting, with the direction and the cancer, so a consumer can "
                    "follow a gene to the pathway a study reports it regulating.",
                    limitations=(
                        Limitation(
                            "A regulator the graph does not already name as a gene "
                            "supplies no row, so a drug or a microRNA regulator is left."
                        ),
                        Limitation(
                            "The pathway is the resource's own name and is not resolved "
                            "onto a pathway record."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene, pathway, direction and cancer the resource "
                        "reports."
                    ),
                ),
            ),
        ),
    )

    regulator = computed_field(
        regulation_key.extract(lambda key: key.regulator),
        definition=FieldDefinition("The regulator's gene symbol."),
        meaning=Omitted,
    )
    pathway = computed_field(
        regulation_key.extract(lambda key: key.pathway),
        definition=FieldDefinition(
            "The pathway's name the resource writes.",
            null_meaning="The row states no pathway.",
        ),
        meaning=Omitted,
    )
    regulation_type = computed_field(
        regulation_key.extract(lambda key: key.regulation_type),
        definition=FieldDefinition(
            "The direction the resource states.",
            null_meaning="The row states no direction.",
        ),
        meaning=Omitted,
    )
    cancer = computed_field(
        regulation_key.extract(lambda key: key.cancer),
        definition=FieldDefinition(
            "The cancer the resource states.",
            null_meaning="The row states no cancer.",
        ),
        meaning=Omitted,
    )
    pmid = computed_field(
        regulation_key.extract(lambda key: key.pmid),
        definition=FieldDefinition(
            "The citation the resource states.",
            null_meaning="The row states no citation.",
        ),
        meaning=Omitted,
    )
