"""Project each regulation row onto the molecule on one side."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.relation.derived.adhesome_regulations.relation import (
    AdhesomeRegulations,
)
from project.relation.derived.ca1_regulations.relation import Ca1Regulations
from project.relation.derived.collectri2_regulations.relation import (
    CollecTri2Regulations,
)
from project.relation.derived.dorothea_regulations.relation import (
    DorotheaRegulations,
)
from project.relation.derived.dorothea_git_regulations.relation import (
    DorotheaGitRegulations,
)
from project.relation.derived.encode_regulations.relation import (
    EncodeRegulations,
)
from project.relation.derived.pazar_regulations.relation import (
    PazarRegulations,
)
from project.relation.derived.transmir_regulations.relation import (
    TransmirRegulations,
)
from project.relation.derived.wang_regulations.relation import WangRegulations
from project.relation.source.collectri.targets import CollecTriTargets
from project.relation.source.trrust.tf_targets import TrrustTargets


regulations = CollecTriTargets.row_source()
directed = TrrustTargets.row_source()
micro_rna = TransmirRegulations.row_source()
adhesion = AdhesomeRegulations.row_source()
sites = PazarRegulations.row_source()
regulons = DorotheaRegulations.row_source()
full_regulons = DorotheaGitRegulations.row_source()
encode_pairs = EncodeRegulations.row_source()
merged = CollecTri2Regulations.row_source()
network_links = WangRegulations.row_source()
map_relations = Ca1Regulations.row_source()


class RegulatingSideRows(Stage(regulations)):
    options = StageOptions(
        name="regulating_side_rows",
        definition=Definition(
            grain="one row per regulation, naming the molecule that regulates",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        regulations.shape.source.alter_rows()
        .drop_null()
        .append("::REGULATES::")
        .append(regulations.shape.target.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            regulations.shape.source.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class RegulatedSideRows(Stage(regulations)):
    options = StageOptions(
        name="regulated_side_rows",
        definition=Definition(
            grain="one row per regulation, naming the molecule that is regulated",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        regulations.shape.source.alter_rows()
        .drop_null()
        .append("::REGULATES::")
        .append(regulations.shape.target.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            regulations.shape.target.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class TrrustRegulatingSideRows(Stage(directed)):
    options = StageOptions(
        name="trrust_regulating_side_rows",
        definition=Definition(
            grain="one row per directed regulation, naming the molecule that regulates",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        directed.shape.regulator.alter_rows()
        .drop_null()
        .append("::REGULATES::")
        .append(directed.shape.target.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            directed.shape.regulator.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class TrrustRegulatedSideRows(Stage(directed)):
    options = StageOptions(
        name="trrust_regulated_side_rows",
        definition=Definition(
            grain="one row per directed regulation, naming the molecule that is regulated",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        directed.shape.regulator.alter_rows()
        .drop_null()
        .append("::REGULATES::")
        .append(directed.shape.target.alter_rows().drop_null()),
        meaning=Omitted,
    )
    symbol = computed_field(
        value_expression("HGNC:").append(
            directed.shape.target.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class TransmirRegulatingSideRows(Stage(micro_rna)):
    options = StageOptions(
        name="transmir_regulating_side_rows",
        definition=Definition(
            grain="one row per regulation, naming the molecule that regulates",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        micro_rna.shape.left_key.append("::REGULATES::")
        .append(micro_rna.shape.right_key)
        .append("::")
        .append(micro_rna.shape.sign),
        meaning=Omitted,
    )
    symbol = computed_field(micro_rna.shape.left_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class TransmirRegulatedSideRows(Stage(micro_rna)):
    options = StageOptions(
        name="transmir_regulated_side_rows",
        definition=Definition(
            grain="one row per regulation, naming the molecule that is regulated",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        micro_rna.shape.left_key.append("::REGULATES::")
        .append(micro_rna.shape.right_key)
        .append("::")
        .append(micro_rna.shape.sign),
        meaning=Omitted,
    )
    symbol = computed_field(micro_rna.shape.right_key, meaning=Omitted)
    namespace = computed_field(value_expression("MIRNA"), meaning=Omitted)


class AdhesomeRegulatingSideRows(Stage(adhesion)):
    options = StageOptions(
        name="adhesome_regulating_side_rows",
        definition=Definition(
            grain="one row per regulation, naming the molecule that regulates",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        adhesion.shape.left_key.append("::REGULATES::")
        .append(adhesion.shape.right_key)
        .append("::")
        .append(adhesion.shape.sign),
        meaning=Omitted,
    )
    symbol = computed_field(adhesion.shape.left_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class AdhesomeRegulatedSideRows(Stage(adhesion)):
    options = StageOptions(
        name="adhesome_regulated_side_rows",
        definition=Definition(
            grain="one row per regulation, naming the molecule that is regulated",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        adhesion.shape.left_key.append("::REGULATES::")
        .append(adhesion.shape.right_key)
        .append("::")
        .append(adhesion.shape.sign),
        meaning=Omitted,
    )
    symbol = computed_field(adhesion.shape.right_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class PazarFactorSideRows(Stage(sites)):
    options = StageOptions(
        name="pazar_factor_side_rows",
        definition=Definition(
            grain="one row per pair, naming the factor",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        sites.shape.left_key.append("::REGULATES::").append(sites.shape.right_key),
        meaning=Omitted,
    )
    symbol = computed_field(sites.shape.left_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class PazarTargetSideRows(Stage(sites)):
    options = StageOptions(
        name="pazar_target_side_rows",
        definition=Definition(
            grain="one row per pair, naming the target gene",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        sites.shape.left_key.append("::REGULATES::").append(sites.shape.right_key),
        meaning=Omitted,
    )
    symbol = computed_field(sites.shape.right_key, meaning=Omitted)
    namespace = computed_field(value_expression("ENSEMBL"), meaning=Omitted)


class DorotheaRegulatingSideRows(Stage(regulons)):
    options = StageOptions(
        name="dorothea_regulating_side_rows",
        definition=Definition(
            grain="one row per regulon, naming the factor that regulates",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        regulons.shape.left_key.append("::REGULATES::").append(
            regulons.shape.right_key
        ),
        meaning=Omitted,
    )
    symbol = computed_field(regulons.shape.left_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class DorotheaRegulatedSideRows(Stage(regulons)):
    options = StageOptions(
        name="dorothea_regulated_side_rows",
        definition=Definition(
            grain="one row per regulon, naming the target that is regulated",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        regulons.shape.left_key.append("::REGULATES::").append(
            regulons.shape.right_key
        ),
        meaning=Omitted,
    )
    symbol = computed_field(regulons.shape.right_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class DorotheaGitRegulatingSideRows(Stage(full_regulons)):
    options = StageOptions(
        name="dorothea_git_regulating_side_rows",
        definition=Definition(
            grain="one row per full regulon, naming the factor that regulates",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        full_regulons.shape.left_key.append("::REGULATES::").append(
            full_regulons.shape.right_key
        ),
        meaning=Omitted,
    )
    symbol = computed_field(full_regulons.shape.left_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class DorotheaGitRegulatedSideRows(Stage(full_regulons)):
    options = StageOptions(
        name="dorothea_git_regulated_side_rows",
        definition=Definition(
            grain="one row per full regulon, naming the target that is regulated",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        full_regulons.shape.left_key.append("::REGULATES::").append(
            full_regulons.shape.right_key
        ),
        meaning=Omitted,
    )
    symbol = computed_field(full_regulons.shape.right_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CollecTri2RegulatingSideRows(Stage(merged)):
    options = StageOptions(
        name="collectri2_regulating_side_rows",
        definition=Definition(
            grain="one row per merged regulation, naming the factor that regulates",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        merged.shape.left_key.append("::REGULATES::").append(merged.shape.right_key),
        meaning=Omitted,
    )
    symbol = computed_field(merged.shape.left_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class CollecTri2RegulatedSideRows(Stage(merged)):
    options = StageOptions(
        name="collectri2_regulated_side_rows",
        definition=Definition(
            grain="one row per merged regulation, naming the target that is regulated",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        merged.shape.left_key.append("::REGULATES::").append(merged.shape.right_key),
        meaning=Omitted,
    )
    symbol = computed_field(merged.shape.right_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class WangRegulatingSideRows(Stage(network_links)):
    options = StageOptions(
        name="wang_regulating_side_rows",
        definition=Definition(
            grain="one row per network link, naming the molecule it runs from",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        network_links.shape.left_key.append("::REGULATES::")
        .append(network_links.shape.right_key)
        .append("::")
        .append(network_links.shape.sign),
        meaning=Omitted,
    )
    symbol = computed_field(network_links.shape.left_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class WangRegulatedSideRows(Stage(network_links)):
    options = StageOptions(
        name="wang_regulated_side_rows",
        definition=Definition(
            grain="one row per network link, naming the molecule it runs to",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        network_links.shape.left_key.append("::REGULATES::")
        .append(network_links.shape.right_key)
        .append("::")
        .append(network_links.shape.sign),
        meaning=Omitted,
    )
    symbol = computed_field(network_links.shape.right_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class EncodeRegulatingSideRows(Stage(encode_pairs)):
    options = StageOptions(
        name="encode_regulating_side_rows",
        definition=Definition(
            grain="one row per encode regulation, naming the factor that regulates",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        encode_pairs.shape.left_key.append("::REGULATES::")
        .append(encode_pairs.shape.right_key)
        .append("::")
        .append(encode_pairs.shape.sign),
        meaning=Omitted,
    )
    symbol = computed_field(encode_pairs.shape.left_key, meaning=Omitted)
    namespace = computed_field(value_expression("HGNC"), meaning=Omitted)


class EncodeRegulatedSideRows(Stage(encode_pairs)):
    options = StageOptions(
        name="encode_regulated_side_rows",
        definition=Definition(
            grain="one row per encode regulation, naming the microRNA that is regulated",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        encode_pairs.shape.left_key.append("::REGULATES::")
        .append(encode_pairs.shape.right_key)
        .append("::")
        .append(encode_pairs.shape.sign),
        meaning=Omitted,
    )
    symbol = computed_field(encode_pairs.shape.right_key, meaning=Omitted)
    namespace = computed_field(value_expression("MIRNA"), meaning=Omitted)


class Ca1RegulatingSideRows(Stage(map_relations)):
    options = StageOptions(
        name="ca1_regulating_side_rows",
        definition=Definition(
            grain="one row per map relation, naming the molecule that regulates",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        map_relations.shape.left_key.append("::REGULATES::")
        .append(map_relations.shape.right_key)
        .append("::")
        .append(map_relations.shape.sign),
        meaning=Omitted,
    )
    symbol = computed_field(map_relations.shape.left_key, meaning=Omitted)
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)


class Ca1RegulatedSideRows(Stage(map_relations)):
    options = StageOptions(
        name="ca1_regulated_side_rows",
        definition=Definition(
            grain="one row per map relation, naming the molecule that is regulated",
            identity=("regulation_key",),
        ),
    )

    regulation_key = computed_field(
        map_relations.shape.left_key.append("::REGULATES::")
        .append(map_relations.shape.right_key)
        .append("::")
        .append(map_relations.shape.sign),
        meaning=Omitted,
    )
    symbol = computed_field(map_relations.shape.right_key, meaning=Omitted)
    namespace = computed_field(value_expression("UNIPROT"), meaning=Omitted)
