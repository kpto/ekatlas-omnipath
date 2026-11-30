"""Bind the phosphatase-substrate rows to the MODIFIES edge."""

from ekatlas import (
    BindingOptions, Claim, EdgeValues, Limitation, Meaning, Purpose,
    edge_binding, value_expression,
)

from project.graph.molecule.modifies__molecule import ModifiesEdge
from project.relation.source.depod.modifications import PhosphataseSubstrates


rows = PhosphataseSubstrates.row_source()


depod_modifies_binding = edge_binding(
    target=ModifiesEdge,
    rows=rows,
    bind=lambda row: EdgeValues(
        build_key=value_expression("DEPOD:")
        .append(row.phosphatase.alter_rows().drop_null())
        .append("::MODIFIES::DEPOD:")
        .append(row.substrate.alter_rows().drop_null())
        .append("::")
        .append(row.dephosphorylation_site.alter_rows().drop_null())
        .append("::Depod"),
        source_build_key=value_expression("DEPOD:").append(
            row.phosphatase.alter_rows().drop_null()
        ),
        target_build_key=value_expression("DEPOD:").append(
            row.substrate.alter_rows().drop_null()
        ),
        properties=ModifiesEdge(
            residue=row.dephosphorylation_site,
            organism=row.substrate_source_organism,
            asserted_by=value_expression("Depod"),
        ),
    ),
    name="depod_modifies",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The phosphatase_substrates relation fulfils the MODIFIES use as the "
                "link from an enzyme to the substrate it dephosphorylates: each row "
                "supplies one edge, keyed by the enzyme, substrate, site and source. "
                "Both participants are keyed in the resource's own system, because its "
                "rows state names of mixed provenance rather than standard symbols.",
                limitations=(
                    Limitation(
                        "The resource states names that are not all standard gene "
                        "symbols, so the graph keys them as the resource writes them and "
                        "does not merge them with the gene space."
                    ),
                    Limitation(
                        "The site is stated as the resource writes it, so a row that "
                        "states no site carries that value."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)
