"""The pathway figures, from the gene and chemical memberships together.

The two membership relations name many of the same figures. A figure the gene
file names keeps the gene file's name; a figure only the chemical file names is
added here, so each pathway figure is one row with one name.
"""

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
    Stage,
    StageOptions,
    computed_field,
)
from ekatlas.distribution.languages.data import RowSource

from project.relation.derived.pfocr_chemical_members.relation import (
    PfocrChemicalMembers,
)
from project.relation.derived.pfocr_members.relation import PfocrMembers


gene_members = PfocrMembers.row_source()
chemical_members = PfocrChemicalMembers.row_source()


class PfocrGeneKeyRows(Stage(gene_members)):
    options = StageOptions(
        name="pfocr_gene_key_rows",
        definition=Definition(
            grain="one row per figure the gene file names",
            identity=("pathway_key",),
        ),
    )

    pathway_key = computed_field(gene_members.shape.pathway_key, meaning=Omitted)


# The figures the gene file names, one row per figure.
gene_keys = PfocrGeneKeyRows.row_source().distinct()

# A chemical figure the gene file names keeps the gene file's row; the join marks
# it so only a figure the gene file does not name is kept from the chemical file.
marked = chemical_members.join(
    gene_keys,
    on=lambda chemical, gene: (chemical.pathway_key, gene.pathway_key),
    how="left",
)

chemical_only = marked.where(
    lambda row: row.right.extract(lambda gene: gene.pathway_key)
    .default_to("")
    .equals("")
)


class PfocrChemicalOnlyRows(Stage(chemical_only)):
    options = StageOptions(
        name="pfocr_chemical_only_rows",
        definition=Definition(
            grain="one row per chemical figure the gene file does not name",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        chemical_only.shape.left.extract(lambda chemical: chemical.pathway_key),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        chemical_only.shape.left.extract(lambda chemical: chemical.pathway_name),
        meaning=Omitted,
    )
    member = computed_field(
        chemical_only.shape.left.extract(lambda chemical: chemical.member),
        meaning=Omitted,
    )


class PfocrPathways(DerivedRelation(gene_members.union(cast(RowSource[PfocrMembers], PfocrChemicalOnlyRows.row_source())))):
    options = DerivedRelationOptions(
        name="pfocr_pathways",
        contract=Contract(
            definition=Definition(
                grain="one row per figure and listed member, gene or chemical",
                identity=("pathway_key", "member"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the memberships the gene and chemical files state, one row "
                    "per figure and member, so the pathway record is keyed from either "
                    "file and a figure both files name is one pathway.",
                    limitations=(
                        Limitation(
                            "A figure both files name keeps the gene file's name; the "
                            "chemical file's name for it is not carried."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one figure and one gene or chemical it lists."),
                ),
            ),
        ),
    )

    pathway_key = computed_field(
        gene_members.shape.pathway_key,
        definition=FieldDefinition("The figure's identifier, with its system."),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        gene_members.shape.pathway_name,
        definition=FieldDefinition(
            "The pathway's name as a file states it.",
            null_meaning="The file states no name.",
        ),
        meaning=Omitted,
    )
    member = computed_field(
        gene_members.shape.member,
        definition=FieldDefinition(
            "The gene's or chemical's identifier as the file lists it.",
            null_meaning="The list states no identifier.",
        ),
        meaning=Omitted,
    )
