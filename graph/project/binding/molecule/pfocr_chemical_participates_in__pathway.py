"""Bind the pathway-figure chemical rows to the PARTICIPATES_IN edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.participates_in__pathway import ParticipatesInEdge
from project.relation.derived.pfocr_chemical_members.relation import (
    PfocrChemicalMembers,
)


members = PfocrChemicalMembers.row_source()


pfocr_chemical_participates_in_binding = edge_binding(
    target=ParticipatesInEdge,
    rows=members,
    bind=lambda row: EdgeValues(
        build_key=row.member.append("::PARTICIPATES_IN::").append(row.pathway_key),
        source_build_key=row.member,
        target_build_key=row.pathway_key,
        properties=ParticipatesInEdge(),
    ),
    name="pfocr_chemical_participates_in",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The pfocr_chemical_members relation fulfils the PARTICIPATES_IN use as "
                "the link from a chemical to a pathway figure that places it: each row "
                "supplies one edge, keyed by the chemical's identifier and the figure's "
                "identifier, covering every membership the file states.",
                limitations=(
                    Limitation(
                        "A row whose chemical identifier or figure identifier is absent "
                        "supplies no edge."
                    ),
                ),
            ),
            claims=(Claim("One membership row produces one PARTICIPATES_IN edge."),),
        ),
    ),
)
