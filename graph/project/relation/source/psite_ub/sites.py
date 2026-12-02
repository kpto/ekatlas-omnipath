"""The ubiquitination-site rows, as the file states them."""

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

from project.asset.psite_ub import PsiteUbiquitination


def _text(value: str, absence: str) -> FieldDefinition:
    return FieldDefinition(value, null_meaning=absence)


class PsiteUbiquitinationSites(SourceRelation[PsiteUbiquitination]):
    options = SourceRelationOptions(
        name="ubiquitination_sites",
        contract=Contract(
            definition=Definition(
                grain="one row per protein, residue and site identifier",
                identity=("acc_id", "mod_rsd", "site_grp_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the ubiquitination sites the resource states, one row per "
                    "protein and residue.",
                    limitations=(
                        Limitation(
                            "A row states a site, not a measurement in a cell and not "
                            "the enzyme that places it."
                        ),
                    ),
                ),
            ),
        ),
    )

    gene: Field[str] = field(
        definition=_text("The protein's gene symbol.", "The row states no symbol."),
        meaning=Omitted,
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
            "The organism the row is stated for.",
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
