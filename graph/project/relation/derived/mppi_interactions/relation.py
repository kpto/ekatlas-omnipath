"""The mammalian physical interactions, keyed by the participants' accessions."""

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
    Shape,
    all_of,
    any_of,
    computed_field,
    value_expression,
)

from project.relation.source.mppi.pairs import MppiRows
from project.relation.source.psi_mi.terms import PsiMiTerms


# A row is read when both participants carry a Swiss-Prot or TrEMBL reference,
# which is a UniProt accession, and the experiment states a method and a
# reference.
rows = MppiRows.row_source().where(
    lambda row: all_of(
        any_of(
            row.db_1.default_to("").equals("SP"),
            row.db_1.default_to("").equals("TREMBL"),
        ),
        any_of(
            row.db_2.default_to("").equals("SP"),
            row.db_2.default_to("").equals("TREMBL"),
        ),
        row.acc_1.default_to("").equals("").not_(),
        row.acc_2.default_to("").equals("").not_(),
        row.method_id.default_to("").equals("").not_(),
        row.pmid.default_to("").equals("").not_(),
    )
)

# The method's identifier is resolved against the vocabulary the graph publishes,
# so a term the vocabulary does not define is left unstated rather than carried
# as a bare string (the export states MI:0044, which the vocabulary lacks).
methods = rows.join(
    PsiMiTerms.row_source(),
    on=lambda row, term: (
        value_expression("MI:").append(row.method_id.default_to("")),
        term.term_id,
    ),
    how="left",
)


class MppiPairKey(Shape):
    symbol_a: Selection[str]
    symbol_b: Selection[str]
    detection_method: Selection[str]
    detection_method_term: Selection[str]
    pmid: Selection[str]


# The same pair may be restated under several elements; the graph keeps one row
# per pair, method and reference.
pairs = methods.group_by(
    keys=MppiPairKey,
    by=lambda row: {
        "symbol_a": value_expression("UNIPROT:").append(
            row.left.extract(lambda source: source.acc_1).default_to("")
        ),
        "symbol_b": value_expression("UNIPROT:").append(
            row.left.extract(lambda source: source.acc_2).default_to("")
        ),
        "detection_method": row.left.extract(lambda source: source.method_label),
        "detection_method_term": row.right.extract(
            lambda term: term.term_id
        ).default_to("unstated"),
        "pmid": row.left.extract(lambda source: source.pmid),
    },
)

pair_key = pairs.shape.by


class MppiInteractions(DerivedRelation(pairs)):
    options = DerivedRelationOptions(
        name="mppi_interactions",
        contract=Contract(
            definition=Definition(
                grain="one row per pair of accessions, method and reference",
                identity=(
                    "symbol_a",
                    "symbol_b",
                    "detection_method_term",
                    "pmid",
                ),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the physical interactions the database records, keyed by the "
                    "participants' UniProt accessions, so a consumer can follow what a "
                    "protein binds in the accession system its structure is stated in.",
                    limitations=(
                        Limitation(
                            "A participant stated in another database (a nucleotide or "
                            "a PIR reference) is not read, because the key is a UniProt "
                            "accession."
                        ),
                        Limitation(
                            "The method's identifier is carried only where the graph's "
                            "MI vocabulary defines it; an identifier the vocabulary "
                            "lacks (the export states MI:0044) is left unstated."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one interaction the database records, with the "
                        "method and the reference it states."
                    ),
                ),
            ),
        ),
    )

    symbol_a = computed_field(
        pair_key.extract(lambda key: key.symbol_a),
        definition=FieldDefinition("The first participant's accession with its system."),
        meaning=Omitted,
    )
    symbol_b = computed_field(
        pair_key.extract(lambda key: key.symbol_b),
        definition=FieldDefinition("The second participant's accession with its system."),
        meaning=Omitted,
    )
    detection_method = computed_field(
        pair_key.extract(lambda key: key.detection_method),
        definition=FieldDefinition(
            "The detection method as the export writes it.",
            null_meaning="The experiment states no method.",
        ),
        meaning=Omitted,
    )
    detection_method_term = computed_field(
        pair_key.extract(lambda key: key.detection_method_term),
        definition=FieldDefinition(
            "The method's vocabulary identifier, or unstated where the graph's "
            "vocabulary does not define it.",
        ),
        meaning=Omitted,
    )
    pmid = computed_field(
        pair_key.extract(lambda key: key.pmid),
        definition=FieldDefinition("The publication identifier the experiment states."),
        meaning=Omitted,
    )
