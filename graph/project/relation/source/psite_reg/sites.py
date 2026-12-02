"""The regulatory-site rows, as the file states them."""

from ekatlas import (
    Contract, Definition, Field, FieldDefinition, Limitation, Meaning, Omitted,
    Purpose, SourceRelation, SourceRelationOptions, field,
)

from project.asset.psite_reg import PsiteRegulatory


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PsiteRegulatorySites(SourceRelation[PsiteRegulatory]):
    options = SourceRelationOptions(
        name="regulatory_sites",
        contract=Contract(
            definition=Definition(
                grain="one row per protein, residue and site identifier",
                identity=("acc_id", "mod_rsd", "site_grp_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the regulatory sites the resource states, one row per protein "
                    "and residue with the function it reports for the site.",
                    limitations=(
                        Limitation(
                            "A row states a site and what curators report it affects; it "
                            "is not a measurement in a cell."
                        ),
                    ),
                ),
            ),
        ),
    )

    acc_id: Field[str] = field(
        definition=_text("The protein's accession.", "The row states no accession."),
        meaning=Omitted,
    )
    mod_rsd: Field[str] = field(
        definition=_text(
            "The modified residue and the kind of modification.",
            "The row states no residue.",
        ),
        meaning=Omitted,
    )
    organism: Field[str] = field(
        definition=_text(
            "The organism the row is stated for, which the row predicate names.",
            "The row states no organism.",
        ),
        meaning=Omitted,
    )
    site_grp_id: Field[str] = field(
        definition=_text(
            "The resource's identifier for the site group.",
            "The row states no identifier.",
        ),
        meaning=Omitted,
    )
    on_function: Field[str] = field(
        definition=_text(
            "The function the resource reports the site to affect.",
            "The row reports none.",
        ),
        meaning=Omitted,
    )
