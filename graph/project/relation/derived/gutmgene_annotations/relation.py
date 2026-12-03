"""The recorded microbe-to-gene effects, one row per effect and study."""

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
    computed_field,
)

from project.relation.source.gutmgene.records import GutmgeneRows


rows = GutmgeneRows.row_source()


class GutmgeneKey(Shape):
    gene_id: Selection[str]
    gut_microbiota: Selection[str]
    alteration: Selection[str]
    host: Selection[str]
    pmid: Selection[str]


# A row whose host gene identifier is absent cannot name a molecule, so the key
# takes the bare identifier and group_by drops the row.
effects = rows.group_by(
    keys=GutmgeneKey,
    by=lambda row: {
        "gene_id": row.gene_id.alter_rows().drop_null(),
        "gut_microbiota": row.gut_microbiota.default_to(""),
        "alteration": row.alteration.default_to(""),
        "host": row.human_mouse.default_to(""),
        "pmid": row.pmid.default_to(""),
    },
)

effect_key = effects.shape.by


class GutmgeneAnnotations(DerivedRelation(effects)):
    options = DerivedRelationOptions(
        name="gutmgene_annotations",
        contract=Contract(
            definition=Definition(
                grain="one row per microbe, host gene, alteration, host and study",
                identity=("gene_id", "gut_microbiota", "alteration", "host", "pmid"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "Read the effects the resource records, one row per microbe and "
                    "host gene, so a consumer can follow which gut microbes a resource "
                    "records as acting on a gene.",
                    limitations=(
                        Limitation(
                            "The effect is a curated association between a gut microbe "
                            "and a host gene, not a direct molecular interaction."
                        ),
                        Limitation(
                            "The host gene is keyed by its Entrez identifier, so a "
                            "human gene and a mouse gene of the same name stay apart."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one effect the resource records, with its microbe, "
                        "host gene, alteration, host and study."
                    ),
                ),
            ),
        ),
    )

    gene_id = computed_field(
        effect_key.extract(lambda key: key.gene_id),
        definition=FieldDefinition("The host gene's Entrez identifier."),
        meaning=Omitted,
    )
    gut_microbiota = computed_field(
        effect_key.extract(lambda key: key.gut_microbiota),
        definition=FieldDefinition(
            "The microbe the resource names.",
            null_meaning="The row names no microbe.",
        ),
        meaning=Omitted,
    )
    alteration = computed_field(
        effect_key.extract(lambda key: key.alteration),
        definition=FieldDefinition(
            "The direction of the effect the resource states.",
            null_meaning="The row states no direction.",
        ),
        meaning=Omitted,
    )
    host = computed_field(
        effect_key.extract(lambda key: key.host),
        definition=FieldDefinition(
            "The host the resource states for the effect.",
            null_meaning="The row states no host.",
        ),
        meaning=Omitted,
    )
    pmid = computed_field(
        effect_key.extract(lambda key: key.pmid),
        definition=FieldDefinition(
            "The study's publication identifier.",
            null_meaning="The row cites no publication.",
        ),
        meaning=Omitted,
    )
