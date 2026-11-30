"""The Ensembl protein identifiers the authority maps onto a gene name."""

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
    computed_field,
    value_expression,
)

from project.expression.upper import upper
from project.relation.source.uniprot_gene_names.rows import GeneNameRows
from project.relation.source.uniprot_protein_ids.rows import ProteinIdRows


# The protein side may state an isoform suffix the gene-name side omits, so the
# suffix is dropped before the two are matched.
joined = ProteinIdRows.row_source().join(
    GeneNameRows.row_source(),
    on=lambda protein, symbol: (
        cast(Selection[str], protein.accession).before_separator("-"),
        cast(Selection[str], symbol.accession),
    ),
    how="inner",
)


class IdmapEnspSymbols(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="idmap_ensp_symbols",
        contract=Contract(
            definition=Definition(
                grain="one row per Ensembl protein identifier and the gene name mapped to the same accession",
                identity=("ensp", "symbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read which gene name an Ensembl protein identifier carries, using the "
                    "accession both mappings name, so a source keyed by Ensembl protein can "
                    "be read in a gene key.",
                    limitations=(
                        Limitation(
                            "The two mappings are joined on the accession they share, so a "
                            "protein the authority maps to one system but not the other is "
                            "absent rather than guessed."
                        ),
                        Limitation(
                            "The protein identifier is stated with a version suffix; the "
                            "graph drops it so the identifier matches the sources that "
                            "state it without one."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one Ensembl protein identifier and the gene name the "
                        "authority maps to the same accession."
                    ),
                ),
            ),
        ),
    )

    ensp = computed_field(
        joined.shape.left.extract(lambda protein: protein.ensp).alter_rows()
        .drop_null()
        .before_separator("."),
        definition=FieldDefinition("The Ensembl protein identifier, without its version."),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            upper(
                joined.shape.right.extract(lambda symbol: symbol.gene_name).alter_rows()
                .drop_null()
            )
        ),
        definition=FieldDefinition("The gene's symbol, with its system."),
        meaning=Omitted,
    )
