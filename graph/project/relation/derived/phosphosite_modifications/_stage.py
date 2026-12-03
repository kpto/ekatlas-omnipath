"""Resolve each catalysis's two molecule references onto their accessions.

The export names a molecule by a reference, sometimes inline and sometimes to a
shared definition, and states the accession separately, so the steps here read
each endpoint's identifier, join it against the reference table and only then
name the molecules the catalysis relates.
"""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.regex_capture import regex_capture
from project.relation.source.phosphosite_catalysis.catalyses import (
    PhosphositeCatalysisRows,
)
from project.relation.source.phosphosite_references.references import (
    PhosphositeReferenceRows,
)


references = PhosphositeReferenceRows.row_source()
catalyses = PhosphositeCatalysisRows.row_source()


class PhosphositeLinkRows(Stage(catalyses)):
    options = StageOptions(
        name="phosphosite_link_rows",
        definition=Definition(
            grain="one row per catalysis, naming each molecule by its reference",
            identity=("catalysis_id",),
        ),
    )

    catalysis_id = computed_field(catalyses.shape.id, meaning=Omitted)
    kinase_ref = computed_field(
        value_expression("po_").append(
            regex_capture(
                catalyses.shape.controller_inline.default_to("")
                .append("|")
                .append(catalyses.shape.controller_ref.default_to("")),
                value_expression("Protein_([0-9]+)"),
            )
        ),
        meaning=Omitted,
    )
    substrate_ref = computed_field(
        value_expression("po_").append(
            regex_capture(
                catalyses.shape.substrate_inline.default_to("")
                .append("|")
                .append(catalyses.shape.substrate_ref.default_to("")),
                value_expression("Protein_([0-9]+)"),
            )
        ),
        meaning=Omitted,
    )


kinase_join = PhosphositeLinkRows.row_source().join(
    references,
    on=lambda link, reference: (link.kinase_ref, reference.id),
    how="inner",
)


class PhosphositeKinaseRows(Stage(kinase_join)):
    options = StageOptions(
        name="phosphosite_kinase_rows",
        definition=Definition(
            grain="one row per catalysis, naming the controlling molecule's accession",
            identity=("catalysis_id",),
        ),
    )

    catalysis_id = computed_field(
        kinase_join.shape.left.extract(lambda row: row.catalysis_id),
        meaning=Omitted,
    )
    kinase_uniprot = computed_field(
        kinase_join.shape.right.extract(lambda row: row.uniprot)
        .alter_rows()
        .drop_null(),
        meaning=Omitted,
    )
    substrate_ref = computed_field(
        kinase_join.shape.left.extract(lambda row: row.substrate_ref),
        meaning=Omitted,
    )


substrate_join = PhosphositeKinaseRows.row_source().join(
    references,
    on=lambda row, reference: (row.substrate_ref, reference.id),
    how="inner",
)


class PhosphositeResolvedRows(Stage(substrate_join)):
    options = StageOptions(
        name="phosphosite_resolved_rows",
        definition=Definition(
            grain="one row per catalysis, naming both molecules' accessions",
            identity=("catalysis_id",),
        ),
    )

    catalysis_id = computed_field(
        substrate_join.shape.left.extract(lambda row: row.catalysis_id),
        meaning=Omitted,
    )
    kinase_uniprot = computed_field(
        substrate_join.shape.left.extract(lambda row: row.kinase_uniprot),
        meaning=Omitted,
    )
    substrate_uniprot = computed_field(
        substrate_join.shape.right.extract(lambda row: row.uniprot)
        .alter_rows()
        .drop_null(),
        meaning=Omitted,
    )
