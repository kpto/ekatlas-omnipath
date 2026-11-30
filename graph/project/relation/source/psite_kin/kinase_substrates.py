"""The kinase-substrate modification rows, as the file states them."""

from ekatlas import (
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.psite_kin import PsiteKinaseSubstrates


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PsiteKinaseSubstratesRows(SourceRelation[PsiteKinaseSubstrates]):
    options = SourceRelationOptions(
        name="kinase_substrates",
        contract=Contract(
            definition=Definition(
                grain="one row per kinase, substrate and modified residue",
                identity=("kin_acc_id", "sub_acc_id", "sub_mod_rsd", "kin_organism"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the kinase-substrate modifications the resource states, one "
                    "row per enzyme, substrate and modified residue.",
                    limitations=(
                        Limitation(
                            "A row states that the resource records the pair; it is "
                            "not a measurement of modification in any cell."
                        ),
                    ),
                ),
            ),
        ),
    )

    gene: Field[str] = field(
        definition=_text(
            "The gene name the source states for the kinase.",
            "The source states no gene name.",
        ),
        meaning=Omitted,
    )
    kinase: Field[str] = field(
        definition=_text(
            "The kinase name the source states.",
            "The source states no kinase name.",
        ),
        meaning=Omitted,
    )
    kin_acc_id: Field[str] = field(
        definition=_text(
            "The accession the source states for the kinase.",
            "The source states no kinase accession.",
        ),
        meaning=Omitted,
    )
    kin_organism: Field[str] = field(
        definition=_text(
            "The organism the source states for the kinase.",
            "The source states no kinase organism.",
        ),
        meaning=Omitted,
    )
    substrate: Field[str] = field(
        definition=_text(
            "The substrate name the source states.",
            "The source states no substrate name.",
        ),
        meaning=Omitted,
    )
    sub_gene_id: Field[str] = field(
        definition=_text(
            "The gene identifier the source states for the substrate.",
            "The source states none.",
        ),
        meaning=Omitted,
    )
    sub_acc_id: Field[str] = field(
        definition=_text(
            "The accession the source states for the substrate.",
            "The source states no substrate accession.",
        ),
        meaning=Omitted,
    )
    sub_gene: Field[str] = field(
        definition=_text(
            "The gene name the source states for the substrate.",
            "The source states none.",
        ),
        meaning=Omitted,
    )
    sub_organism: Field[str] = field(
        definition=_text(
            "The organism the source states for the substrate.",
            "The source states no substrate organism.",
        ),
        meaning=Omitted,
    )
    sub_mod_rsd: Field[str] = field(
        definition=_text(
            "The modified residue the source states for the substrate.",
            "The source states no modified residue.",
        ),
        meaning=Omitted,
    )
    site_grp_id: Field[str] = field(
        definition=_text(
            "The source's own identifier for the modification site group.",
            "The source states no site identifier.",
        ),
        meaning=Omitted,
    )
    site_7_aa: Field[str] = field(
        definition=_text(
            "The sequence context the source states around the residue.",
            "The source states no context.",
        ),
        meaning=Omitted,
    )
    domain: Field[str] = field(
        definition=_text(
            "The domain the source states for the substrate.",
            "The source states no domain.",
        ),
        meaning=Omitted,
    )
    in_vivo_rxn: Field[str] = field(
        definition=_text(
            "Whether the source states an in vivo reaction.",
            "The source states none.",
        ),
        meaning=Omitted,
    )
    in_vitro_rxn: Field[str] = field(
        definition=_text(
            "Whether the source states an in vitro reaction.",
            "The source states none.",
        ),
        meaning=Omitted,
    )
    cst_cat: Field[str] = field(
        definition=_text(
            "The source's own catalogue number for the antibody, where it states one.",
            "The source states none.",
        ),
        meaning=Omitted,
    )
