"""The metabolite-protein links, one row per pair."""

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
    computed_field,
)
from ekatlas.distribution.languages.data import RowSource

from project.relation.derived.mrclinksdb_links._stage import (
    MouseReceptorLinkRows,
    MouseTransporterLinkRows,
    ReceptorLinkRows,
    TransporterLinkRows,
)


# The link stages publish the same fields with the same types, so their rows
# stack; the cast states that shared read contract.
links = (
    ReceptorLinkRows.row_source()
    .union(cast(RowSource[ReceptorLinkRows], TransporterLinkRows.row_source()))
    .union(cast(RowSource[ReceptorLinkRows], MouseReceptorLinkRows.row_source()))
    .union(cast(RowSource[ReceptorLinkRows], MouseTransporterLinkRows.row_source()))
)


class MrclinksdbLinks(DerivedRelation(links)):
    options = DerivedRelationOptions(
        name="mrclinksdb_links",
        contract=Contract(
            definition=Definition(
                grain="one row per metabolite and protein the resource links",
                identity=("metabolite_key", "protein_key"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the links the resource records between a metabolite and a "
                    "protein, one row per pair, so a consumer can follow a metabolite "
                    "to the proteins it is reported to bind.",
                    limitations=(
                        Limitation(
                            "The resource records two kinds of link - a receptor and a "
                            "transporter - and the relation states the pair without "
                            "naming which kind it is."
                        ),
                        Limitation(
                            "A pair the resource states in both files is one row."
                        ),
                    ),
                ),
                claims=(
                    Claim("One row is one metabolite and one protein the resource links."),
                ),
            ),
        ),
    )

    metabolite_key = computed_field(
        links.shape.metabolite_key,
        definition=FieldDefinition("The metabolite's identifier, with its system."),
        meaning=Omitted,
    )
    protein_key = computed_field(
        links.shape.protein_key,
        definition=FieldDefinition("The protein's accession, with its system."),
        meaning=Omitted,
    )
