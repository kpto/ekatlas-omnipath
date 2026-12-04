"""Each domain region on a protein the graph names, with its published family."""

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
    value_expression,
)

from project.relation.derived.pfam_terms.relation import PfamTerms
from project.relation.derived.molecules.relation import Molecules
from project.relation.source.pfam_up.regions import PfamRegions


regions = PfamRegions.row_source()
proteins = Molecules.row_source()
families = PfamTerms.row_source()


# The table states regions for the resource's whole sequence model; keeping only
# the rows whose sequence accession is a protein the graph names leaves the
# domains of the named proteins.
named = regions.join(
    proteins,
    on=lambda region, protein: (
        value_expression("UNIPROT:").append(
            region.pfamseq_acc.alter_rows().drop_null()
        ),
        protein.symbol,
    ),
    how="inner",
)


class PfamNamedRegionRows(Stage(named)):
    options = StageOptions(
        name="pfam_named_region_rows",
        definition=Definition(
            grain="one row per region on a named protein",
            identity=("accession", "term_id", "seq_start", "seq_end"),
        ),
    )

    accession = computed_field(
        named.shape.left.extract(lambda region: region.pfamseq_acc), meaning=Omitted
    )
    term_id = computed_field(
        named.shape.left.extract(lambda region: region.pfama_acc), meaning=Omitted
    )
    seq_start = computed_field(
        named.shape.left.extract(lambda region: region.seq_start), meaning=Omitted
    )
    seq_end = computed_field(
        named.shape.left.extract(lambda region: region.seq_end), meaning=Omitted
    )


# The family vocabulary the graph publishes does not hold every family the table
# names, so the family is read against it and left unstated where it does not.
resolved = PfamNamedRegionRows.row_source().join(
    families,
    on=lambda row, family: (row.term_id, family.term_id),
    how="left",
)


class PfamDomainAnnotations(DerivedRelation(resolved)):
    options = DerivedRelationOptions(
        name="pfam_domain_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per region on a named protein",
                identity=("accession", "term_id", "seq_start", "seq_end"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the families a protein family resource matches in the proteins "
                    "the graph names, one row per region, so a consumer can read a named "
                    "protein's parts and reach the family the graph publishes for it.",
                    limitations=(
                        Limitation(
                            "A region is present only where its sequence accession is a "
                            "protein the graph names, so the resource's other sequences "
                            "are left."
                        ),
                        Limitation(
                            "The family vocabulary the graph publishes does not hold every "
                            "family the table names, so a family it does not publish is "
                            "left unstated while the accession stays carried."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one region of a named protein and the family the "
                        "resource matches in it."
                    ),
                ),
            ),
        ),
    )

    accession = computed_field(
        resolved.shape.left.extract(lambda row: row.accession),
        definition=FieldDefinition("The protein's accession."),
        meaning=Omitted,
    )
    term_id = computed_field(
        resolved.shape.left.extract(lambda row: row.term_id),
        definition=FieldDefinition("The family's accession."),
        meaning=Omitted,
    )
    seq_start = computed_field(
        resolved.shape.left.extract(lambda row: row.seq_start),
        definition=FieldDefinition(
            "The region's first residue.",
            null_meaning="The row states no start.",
        ),
        meaning=Omitted,
    )
    seq_end = computed_field(
        resolved.shape.left.extract(lambda row: row.seq_end),
        definition=FieldDefinition(
            "The region's last residue.",
            null_meaning="The row states no end.",
        ),
        meaning=Omitted,
    )
    published_term = computed_field(
        resolved.shape.right.extract(lambda family: family.term_id),
        definition=FieldDefinition(
            "The family's identifier in the published vocabulary.",
            null_meaning="The graph does not publish a term for the family.",
        ),
        meaning=Omitted,
    )
