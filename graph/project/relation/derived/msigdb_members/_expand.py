"""Expand each gene-set line to one row per listed gene."""

from ekatlas import (
    Definition,
    Omitted,
    Stage,
    StageOptions,
    computed_field,
    value_expression,
)

from project.expression.split_text import split_text
from project.relation.source.msigdb.gene_sets import MsigdbGeneSets
from project.relation.source.msigdb_go_bp.gene_sets import MsigdbGoBpGeneSets
from project.relation.source.msigdb_kegg.gene_sets import MsigdbKeggGeneSets
from project.relation.source.msigdb_reactome.gene_sets import MsigdbReactomeGeneSets
from project.relation.source.msigdb_immune.gene_sets import MsigdbImmuneGeneSets
from project.relation.source.msigdb_go_mf.gene_sets import MsigdbGoMfGeneSets
from project.relation.source.msigdb_hpo.gene_sets import MsigdbHpoGeneSets
from project.relation.source.msigdb_go_cc.gene_sets import MsigdbGoCcGeneSets
from project.relation.source.msigdb_c1.gene_sets import MsigdbC1GeneSets
from project.relation.source.msigdb_biocarta.gene_sets import (
    MsigdbBiocartaGeneSets,
)
from project.relation.source.msigdb_tft.gene_sets import MsigdbTftGeneSets
from project.relation.source.msigdb_cgp.gene_sets import MsigdbCgpGeneSets
from project.relation.source.msigdb_cgn.gene_sets import MsigdbCgnGeneSets
from project.relation.source.msigdb_pid.gene_sets import MsigdbPidGeneSets
from project.relation.source.msigdb_hallmark.gene_sets import (
    MsigdbHallmarkGeneSets,
)
from project.relation.source.msigdb_wikipathways.gene_sets import (
    MsigdbWikipathwaysGeneSets,
)
from project.relation.source.msigdb_c6.gene_sets import MsigdbC6GeneSets


sets = MsigdbGeneSets.row_source()
go_bp_sets = MsigdbGoBpGeneSets.row_source()
kegg_sets = MsigdbKeggGeneSets.row_source()
reactome_sets = MsigdbReactomeGeneSets.row_source()
immune_sets = MsigdbImmuneGeneSets.row_source()
go_mf_sets = MsigdbGoMfGeneSets.row_source()
hpo_sets = MsigdbHpoGeneSets.row_source()
go_cc_sets = MsigdbGoCcGeneSets.row_source()
c1_sets = MsigdbC1GeneSets.row_source()
biocarta_sets = MsigdbBiocartaGeneSets.row_source()
tft_sets = MsigdbTftGeneSets.row_source()
cgp_sets = MsigdbCgpGeneSets.row_source()
cgn_sets = MsigdbCgnGeneSets.row_source()
pid_sets = MsigdbPidGeneSets.row_source()
hallmark_sets = MsigdbHallmarkGeneSets.row_source()
wiki_sets = MsigdbWikipathwaysGeneSets.row_source()
c6_sets = MsigdbC6GeneSets.row_source()


class MsigdbMemberRows(Stage(sets)):
    options = StageOptions(
        name="msigdb_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    # The file's second column is the set's web page; the name is its identifier.
    pathway_name = computed_field(
        sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbGoBpMemberRows(Stage(go_bp_sets)):
    options = StageOptions(
        name="msigdb_go_bp_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            go_bp_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        go_bp_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            go_bp_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbKeggMemberRows(Stage(kegg_sets)):
    options = StageOptions(
        name="msigdb_kegg_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            kegg_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        kegg_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            kegg_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbReactomeMemberRows(Stage(reactome_sets)):
    options = StageOptions(
        name="msigdb_reactome_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            reactome_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        reactome_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            reactome_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbImmuneMemberRows(Stage(immune_sets)):
    options = StageOptions(
        name="msigdb_immune_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            immune_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        immune_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            immune_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbGoMfMemberRows(Stage(go_mf_sets)):
    options = StageOptions(
        name="msigdb_go_mf_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            go_mf_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        go_mf_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            go_mf_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbHpoMemberRows(Stage(hpo_sets)):
    options = StageOptions(
        name="msigdb_hpo_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            hpo_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        hpo_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            hpo_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbGoCcMemberRows(Stage(go_cc_sets)):
    options = StageOptions(
        name="msigdb_go_cc_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            go_cc_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        go_cc_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            go_cc_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbC1MemberRows(Stage(c1_sets)):
    options = StageOptions(
        name="msigdb_c1_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            c1_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        c1_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            c1_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbBiocartaMemberRows(Stage(biocarta_sets)):
    options = StageOptions(
        name="msigdb_biocarta_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            biocarta_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        biocarta_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            biocarta_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbTftMemberRows(Stage(tft_sets)):
    options = StageOptions(
        name="msigdb_tft_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            tft_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        tft_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            tft_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbCgpMemberRows(Stage(cgp_sets)):
    options = StageOptions(
        name="msigdb_cgp_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            cgp_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        cgp_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            cgp_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbCgnMemberRows(Stage(cgn_sets)):
    options = StageOptions(
        name="msigdb_cgn_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            cgn_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        cgn_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            cgn_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbPidMemberRows(Stage(pid_sets)):
    options = StageOptions(
        name="msigdb_pid_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            pid_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        pid_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            pid_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbHallmarkMemberRows(Stage(hallmark_sets)):
    options = StageOptions(
        name="msigdb_hallmark_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            hallmark_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        hallmark_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            hallmark_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbWikipathwaysMemberRows(Stage(wiki_sets)):
    options = StageOptions(
        name="msigdb_wikipathways_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            wiki_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        wiki_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            wiki_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )


class MsigdbC6MemberRows(Stage(c6_sets)):
    options = StageOptions(
        name="msigdb_c6_member_rows",
        definition=Definition(
            grain="one row per set and listed gene",
            identity=("pathway_key", "member"),
        ),
    )

    pathway_key = computed_field(
        value_expression("MSIGDB:").append(
            c6_sets.shape.set_id.alter_rows().drop_null()
        ),
        meaning=Omitted,
    )
    pathway_name = computed_field(
        c6_sets.shape.set_id.alter_rows().drop_null(), meaning=Omitted
    )
    member = computed_field(
        split_text(
            c6_sets.shape.members.alter_rows().drop_null(),
            value_expression("\t"),
        )
        .alter_rows()
        .expand(),
        meaning=Omitted,
    )
