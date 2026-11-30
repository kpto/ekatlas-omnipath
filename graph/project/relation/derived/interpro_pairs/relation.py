"""The protein and family pairs, with the family resolved onto its entry."""

from ekatlas import (
    Claim, Contract, Definition, DerivedRelation, DerivedRelationOptions,
    FieldDefinition, Limitation, Meaning, Omitted, Purpose, computed_field,
)

from project.relation.source.interpro_annotations.residues import (
    InterproAnnotationRows,
)
from project.relation.source.interpro_entries.entries import InterproEntryRows


rows = InterproAnnotationRows.row_source()

joined = rows.join(
    InterproEntryRows.row_source(),
    on=lambda annotation, entry: (annotation.interpro, entry.id),
    how="inner",
).distinct()


class InterproPairs(DerivedRelation(joined)):
    options = DerivedRelationOptions(
        name="interpro_pairs",
        contract=Contract(
            definition=Definition(
                grain="one row per protein region and family entry the vocabulary defines",
                identity=("accession", "term_id"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the proteins and the families their regions belong to, one row "
                    "per protein and family, so a consumer can read a protein's parts.",
                    limitations=(
                        Limitation(
                            "A pair whose family the vocabulary does not define is absent "
                            "rather than guessed."
                        ),
                        Limitation("The region bounds the rows state are not carried."),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one protein and one family the table states and the "
                        "vocabulary defines."
                    ),
                ),
            ),
        ),
    )

    accession = computed_field(
        joined.shape.left.extract(lambda annotation: annotation.uniprot).alter_rows()
        .drop_null(),
        definition=FieldDefinition("The protein's accession."),
        meaning=Omitted,
    )
    term_id = computed_field(
        joined.shape.right.extract(lambda entry: entry.id).alter_rows().drop_null(),
        definition=FieldDefinition("The family's identifier."),
        meaning=Omitted,
    )
    term_name = computed_field(
        joined.shape.right.extract(lambda entry: entry.short_name).alter_rows()
        .drop_null(),
        definition=FieldDefinition("The family's short name."),
        meaning=Omitted,
    )
