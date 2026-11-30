"""Bind the curated causal actions to the ACTS_ON edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
)

from project.graph.molecule.acts_on__molecule import ActsOnEdge
from project.relation.source.signor.actions import SignorActions


actions = SignorActions.row_source()


acts_on_binding = edge_binding(
    target=ActsOnEdge,
    rows=actions,
    bind=lambda row: EdgeValues(
        build_key=row.signor_id.alter_rows().drop_null(),
        source_build_key=row.databasea.alter_rows()
        .drop_null()
        .append(":")
        .append(row.ida.alter_rows().drop_null()),
        target_build_key=row.databaseb.alter_rows()
        .drop_null()
        .append(":")
        .append(row.idb.alter_rows().drop_null()),
        properties=ActsOnEdge(
            effect=row.effect,
            mechanism=row.mechanism,
            residue=row.residue,
            reference=row.pmid,
        ),
    ),
    name="signor_acts_on",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The actions relation fulfils the ACTS_ON use as the link from the "
                "molecule that acts to the molecule acted on: each row supplies one "
                "edge, keyed by the source's own action identifier, covering every "
                "action the source states and carrying its effect, mechanism, "
                "residue and reference.",
                limitations=(
                    Limitation(
                        "A row whose acting or acted-on accession is absent supplies "
                        "no edge, and a row the source records against a complex is "
                        "read only through the two molecule ends it states."
                    ),
                ),
            ),
            claims=(Claim("One source action row produces one ACTS_ON edge."),),
        ),
    ),
)
