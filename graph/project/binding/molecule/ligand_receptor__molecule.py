"""Bind the ligand-receptor rows to the LIGAND_RECEPTOR edge."""

from ekatlas import (
    BindingOptions,
    Claim,
    EdgeValues,
    Limitation,
    Meaning,
    Purpose,
    edge_binding,
    value_expression,
)

from project.graph.molecule.ligand_receptor__molecule import LigandReceptorEdge
from project.relation.derived.connectomedb_pairs.relation import ConnectomedbPairs
from project.relation.source.cellcall.pairs import CellcallPairs
from project.relation.derived.cellchat_members.relation import CellChatMembers
from project.relation.derived.neuronchat_members.relation import NeuronChatMembers
from project.relation.derived.icellnet_members.relation import IcellnetMembers
from project.relation.source.celltalkdb.pairs import CellTalkPairs
from project.relation.source.cellinker.pairs import CellinkerPairs
from project.relation.source.connectomedb2025.ligand_receptor import (
    ConnectomeDb2025Pairs,
)
from project.relation.source.embrace.pairs import EmbracePairs
from project.relation.source.italk.pairs import ItalkPairs
from project.relation.source.lrdb.pairs import LrdbPairs
from project.relation.source.talklr.pairs import TalklrPairs
from project.relation.source.connectomedb2020.ligand_receptor import (
    ConnectomeDbPairs,
)


pairs = ConnectomeDbPairs.row_source()


ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=pairs,
    bind=lambda row: EdgeValues(
        build_key=row.ligand_gene_symbol.alter_rows()
        .drop_null()
        .append("::LIGAND_RECEPTOR::")
        .append(row.receptor_gene_symbol.alter_rows().drop_null())
        .append("::ConnectomeDB"),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_gene_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_gene_symbol.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=row.ligand_location,
            asserted_by=value_expression("ConnectomeDB"),
        ),
    ),
    name="connectomedb_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ligand_receptor relation fulfils the LIGAND_RECEPTOR use as the "
                "link from a ligand to the receptor the source records with it: each "
                "row supplies one edge, keyed by the two gene symbols, covering every "
                "pair the source states and carrying the location it records for the "
                "ligand.",
                limitations=(
                    Limitation(
                        "A row whose ligand or receptor symbol is absent supplies no "
                        "edge, and the edge carries no reference because the source "
                        "writes it inside markup the graph does not read."
                    ),
                ),
            ),
            claims=(
                Claim("One ligand-receptor row produces one edge."),
            ),
        ),
    ),
)


workbook_pairs = EmbracePairs.row_source()


workbook_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=workbook_pairs,
    bind=lambda row: EdgeValues(
        build_key=row.ligand_symbol.alter_rows()
        .drop_null()
        .append("::LIGAND_RECEPTOR::")
        .append(row.receptor_symbol.alter_rows().drop_null())
        .append("::EMBRACE"),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_symbol.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("EMBRACE"),
        ),
    ),
    name="embrace_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The ligand_receptor_pairs relation fulfils the LIGAND_RECEPTOR use as "
                "the link from a ligand to the receptor the workbook pairs it with: "
                "each row supplies one edge, keyed by the two gene symbols, covering "
                "every pair the workbook states, and carrying unstated for the "
                "location because the workbook records none.",
                limitations=(
                    Limitation(
                        "A row whose ligand or receptor symbol is absent supplies no "
                        "edge; the workbook states mouse symbols, so its pairs do not "
                        "merge with a human source's pairs for the same genes."
                    ),
                ),
            ),
            claims=(Claim("One workbook row produces one edge."),),
        ),
    ),
)


talklr_pairs = TalklrPairs.row_source()


talklr_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=talklr_pairs,
    bind=lambda row: EdgeValues(
        build_key=row.ligand_approvedsymbol.alter_rows()
        .drop_null()
        .append("::LIGAND_RECEPTOR::")
        .append(row.receptor_approvedsymbol.alter_rows().drop_null())
        .append("::TalkLR"),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_approvedsymbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_approvedsymbol.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("TalkLR"),
        ),
    ),
    name="talklr_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The talklr_pairs relation fulfils the LIGAND_RECEPTOR use as the "
                "link from a ligand to the receptor the resource pairs it with: each "
                "row supplies one edge, keyed by the two approved symbols, "
                "covering every pair the resource states, and carrying unstated for the "
                "location because the resource records none.",
                limitations=(
                    Limitation(
                        "A row whose ligand or receptor symbol is absent supplies no "
                        "edge; the resource's support columns and reference are not read."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)


lrdb_pairs = LrdbPairs.row_source()


lrdb_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=lrdb_pairs,
    bind=lambda row: EdgeValues(
        build_key=row.ligand.alter_rows()
        .drop_null()
        .append("::LIGAND_RECEPTOR::")
        .append(row.receptor.alter_rows().drop_null())
        .append("::LRdb"),
        source_build_key=value_expression("HGNC:").append(
            row.ligand.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("LRdb"),
        ),
    ),
    name="lrdb_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The lrdb_pairs relation fulfils the LIGAND_RECEPTOR use as "
                "the link from a ligand to the receptor the resource pairs it with: "
                "each row supplies one edge, keyed by the two symbols and the source, "
                "covering every pair the resource states, and carrying unstated for the "
                "location because the resource records none.",
                limitations=(
                    Limitation(
                        "The edge carries no reference, because the resource states "
                        "them in a column the graph does not read."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)


cellinker_pairs = CellinkerPairs.row_source()


cellinker_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=cellinker_pairs,
    bind=lambda row: EdgeValues(
        build_key=row.ligand_symbol.alter_rows()
        .drop_null()
        .append("::LIGAND_RECEPTOR::")
        .append(row.receptor_symbol.alter_rows().drop_null())
        .append("::Cellinker"),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_symbol.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=row.ligand_location,
            asserted_by=value_expression("Cellinker"),
        ),
    ),
    name="cellinker_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cellinker_pairs relation fulfils the LIGAND_RECEPTOR use as "
                "the link from a ligand to the receptor the resource pairs it with: "
                "each row supplies one edge, keyed by the two symbols and the source, "
                "covering every pair the resource states and carrying the location it "
                "records for the ligand.",
                limitations=(
                    Limitation(
                        "The edge carries no interaction type and no reference, because "
                        "the graph reads neither."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)


later_pairs = ConnectomeDb2025Pairs.row_source()


connectomedb2025_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=later_pairs,
    bind=lambda row: EdgeValues(
        build_key=row.ligand_symbols.alter_rows()
        .drop_null()
        .append("::LIGAND_RECEPTOR::")
        .append(row.receptor_symbols.alter_rows().drop_null())
        .append("::ConnectomeDB2025"),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_symbols.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_symbols.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("ConnectomeDB2025"),
        ),
    ),
    name="connectomedb2025_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The connectomedb2025_pairs relation fulfils the LIGAND_RECEPTOR use "
                "as the link from a ligand to the receptor the resource pairs it with: "
                "each row supplies one edge, keyed by the two symbols and the source, "
                "covering every pair the later release states.",
                limitations=(
                    Limitation(
                        "The pairs may coincide with the earlier release the graph also "
                        "reads; both are stated, each with its own source."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)


cellcall_pairs = CellcallPairs.row_source()


cellcall_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=cellcall_pairs,
    bind=lambda row: EdgeValues(
        build_key=row.ligand_symbol.alter_rows()
        .drop_null()
        .append("::LIGAND_RECEPTOR::")
        .append(row.receptor_symbol.alter_rows().drop_null())
        .append("::CellCall"),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_symbol.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("CellCall"),
        ),
    ),
    name="cellcall_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cellcall_pairs relation fulfils the LIGAND_RECEPTOR use as the "
                "link from a ligand to the receptor the resource pairs it with: each "
                "row supplies one edge, keyed by the two symbols and the source, "
                "covering every pair the resource states.",
                limitations=(
                    Limitation(
                        "The factor and pathway the resource states with each pair are "
                        "not carried."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)


celltalk = CellTalkPairs.row_source()


celltalk_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=celltalk,
    bind=lambda row: EdgeValues(
        build_key=row.ligand_gene_symbol.alter_rows()
        .drop_null()
        .append("::LIGAND_RECEPTOR::")
        .append(row.receptor_gene_symbol.alter_rows().drop_null())
        .append("::CellTalkDB"),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_gene_symbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_gene_symbol.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("CellTalkDB"),
        ),
    ),
    name="celltalkdb_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The celltalk_pairs relation fulfils the LIGAND_RECEPTOR use as the "
                "link from a ligand to the receptor the resource pairs it with: each "
                "row supplies one edge, keyed by the two symbols and the source, "
                "covering every pair the resource states.",
                limitations=(
                    Limitation(
                        "The identifiers and the reference the resource states with "
                        "each pair are not carried."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)


italk = ItalkPairs.row_source()


italk_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=italk,
    bind=lambda row: EdgeValues(
        build_key=row.ligand_approvedsymbol.alter_rows()
        .drop_null()
        .append("::LIGAND_RECEPTOR::")
        .append(row.receptor_approvedsymbol.alter_rows().drop_null())
        .append("::iTALK"),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_approvedsymbol.alter_rows().drop_null()
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_approvedsymbol.alter_rows().drop_null()
        ),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("iTALK"),
        ),
    ),
    name="italk_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The italk_pairs relation fulfils the LIGAND_RECEPTOR use as the link "
                "from a ligand to the receptor the resource pairs it with: each row "
                "supplies one edge, keyed by the two symbols and the source, covering "
                "every pair the resource states.",
                limitations=(
                    Limitation(
                        "The names and the classification the resource states with "
                        "each pair are not carried."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)


cellchat = CellChatMembers.row_source()


cellchat_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=cellchat,
    bind=lambda row: EdgeValues(
        build_key=row.left_symbol
        .append("::LIGAND_RECEPTOR::")
        .append(row.right_symbol)
        .append("::CellChatDB::")
        .append(row.interaction_name),
        source_build_key=value_expression("HGNC:").append(
            row.left_symbol
        ),
        target_build_key=value_expression("HGNC:").append(
            row.right_symbol
        ),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("CellChatDB"),
        ),
    ),
    name="cellchatdb_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The cellchat_members relation fulfils the LIGAND_RECEPTOR use as the "
                "link from a ligand to the receptor the resource pairs it with: each "
                "row supplies one edge, keyed by the two symbols, the source and "
                "the interaction, covering every pair the resource states, with a "
                "complex side read as its members.",
                limitations=(
                    Limitation(
                        "The pathway, the agonist and the antagonist the resource "
                        "states with each pair are not carried; a pair the resource "
                        "states with a complex is stated against each member, which is "
                        "a weaker claim than the resource's."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)


neurotransmission = NeuronChatMembers.row_source()


neurotransmission_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=neurotransmission,
    bind=lambda row: EdgeValues(
        build_key=row.left_symbol
        .append("::LIGAND_RECEPTOR::")
        .append(row.right_symbol)
        .append("::NeuronChat::")
        .append(row.interaction_name),
        source_build_key=value_expression("HGNC:").append(row.left_symbol),
        target_build_key=value_expression("HGNC:").append(row.right_symbol),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("NeuronChat"),
        ),
    ),
    name="neuronchat_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The neuronchat_members relation fulfils the LIGAND_RECEPTOR use as "
                "the link from a ligand contributor to the receptor subunit the "
                "resource places with it: each row supplies one edge, keyed by the two "
                "symbols, the source and the interaction, covering every contributor "
                "the resource states, with a multi-molecule side read apart.",
                limitations=(
                    Limitation(
                        "The coefficient, the activator, the inhibitor and the "
                        "interacting proteins the resource states are not carried; a "
                        "ligand the resource records with several contributors is "
                        "stated against each, which is a weaker claim than the "
                        "resource's."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)


icellnet = IcellnetMembers.row_source()


icellnet_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=icellnet,
    bind=lambda row: EdgeValues(
        build_key=row.left_symbol.append("::LIGAND_RECEPTOR::")
        .append(row.right_symbol)
        .append("::ICELLNET::")
        .append(row.reference),
        source_build_key=value_expression("HGNC:").append(row.left_symbol),
        target_build_key=value_expression("HGNC:").append(row.right_symbol),
        properties=LigandReceptorEdge(
            ligand_location=value_expression("unstated"),
            asserted_by=value_expression("ICELLNET"),
        ),
    ),
    name="icellnet_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The icellnet_members relation fulfils the LIGAND_RECEPTOR use as the "
                "link from a ligand to the receptor the resource pairs it with: each "
                "row supplies one edge, keyed by the two symbols, the source and the "
                "reference, covering every pair the resource states and carrying the "
                "reference it cites.",
                limitations=(
                    Limitation(
                        "The family and alias the resource states with each pair are "
                        "not carried; a pair the resource states with several subunits "
                        "on a side is stated against each member, which is a weaker "
                        "claim than the resource's."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)


full_pairs = ConnectomedbPairs.row_source()


connectomedb_full_ligand_receptor_binding = edge_binding(
    target=LigandReceptorEdge,
    rows=full_pairs,
    bind=lambda row: EdgeValues(
        build_key=row.ligand_gene_symbol.append("::LIGAND_RECEPTOR::")
        .append(row.receptor_gene_symbol)
        .append("::ConnectomeDB_full"),
        source_build_key=value_expression("HGNC:").append(
            row.ligand_gene_symbol
        ),
        target_build_key=value_expression("HGNC:").append(
            row.receptor_gene_symbol
        ),
        properties=LigandReceptorEdge(
            ligand_location=row.ligand_location,
            asserted_by=value_expression("ConnectomeDB"),
        ),
    ),
    name="connectomedb_full_ligand_receptor",
    options=BindingOptions(
        meaning=Meaning(
            purpose=Purpose(
                "The connectomedb_pairs relation fulfils the LIGAND_RECEPTOR use as "
                "the link from a human ligand to the human receptor the resource pairs "
                "it with: each row supplies one edge, keyed by the two symbols and the "
                "source, covering every human pair the resource states and carrying "
                "the ligand's location.",
                limitations=(
                    Limitation(
                        "The alias lists and the evidence type are not carried; a pair "
                        "the resource states for several organisms is one human pair."
                    ),
                ),
            ),
            claims=(Claim("One resource row produces one edge."),),
        ),
    ),
)
