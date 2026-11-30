"""The Ensembl protein identifiers the identity map resolves onto a symbol."""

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

from project.relation.derived.molecule_identity.relation import MoleculeIdentity
from project.relation.source.gene2ensembl.genes import GeneRecords


genev = GeneRecords.row_source()

joined = genev.join(
    MoleculeIdentity.row_source(),
    on=lambda gene, link: (
        value_expression("ENTREZ:").append(gene.geneid.default_to("")),
        link.source_symbol,
    ),
    how="inner",
)


class EnsemblProteinSymbols(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="ensp_symbols",
        contract=Contract(
            definition=Definition(
                grain="one row per Ensembl protein identifier and the gene symbol the identity map states",
                identity=("ensp", "symbol"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read which gene symbol an Ensembl protein identifier resolves to, "
                    "so a source keyed by Ensembl protein can be read in a gene key.",
                    limitations=(
                        Limitation(
                            "A protein appears only where the identity map already links "
                            "its gene identifier to a symbol, so an unlinked gene is "
                            "absent rather than guessed."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one Ensembl protein identifier and the symbol the "
                        "graph's identity links state for its gene."
                    ),
                ),
            ),
        ),
    )

    # The table states the identifier with a version suffix and the interaction
    # resource states it without one, so the version is dropped before the join.
    ensp = computed_field(
        cast(
            Selection[str],
            joined.shape.left.extract(
                lambda gene: gene.ensembl_protein_identifier
            ),
        ).before_separator("."),
        definition=FieldDefinition("The Ensembl protein identifier."),
        meaning=Omitted,
    )
    symbol = computed_field(
        joined.shape.right.extract(lambda link: link.canonical_symbol),
        definition=FieldDefinition("The gene's symbol, with its system."),
        meaning=Omitted,
    )
