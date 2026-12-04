"""The project compiles and the published graph satisfies its structural rules.

The structural test reads the graph an ``ekatlas run`` already published rather
than building a second copy, so a full build is not repeated inside the suite.
Run ``ekatlas run --project project`` first; without a build the test is skipped.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from ekatlas import compile, create_blueprint

from project.manifest import blueprint as blueprint_declaration
from project.manifest import workflow as workflow_declaration


def create_project_blueprint():
    """Build the blueprint the manifest declares; the CLI does this by default."""
    return create_blueprint(
        namespace_path=blueprint_declaration.namespace_path,
        bindings=blueprint_declaration.bindings,
        languages=blueprint_declaration.languages,
    )


def compile_project():
    """Compile the workflow the manifest declares."""
    return compile(
        blueprint=create_project_blueprint(),
        planners=workflow_declaration.planners,
        toolchain=workflow_declaration.toolchain,
    )


def test_the_project_compiles() -> None:
    assert create_project_blueprint().graph_declaration is not None
    assert compile_project() is not None


def test_the_published_graph_is_connected_with_no_orphans_or_duplicates() -> None:
    published = Path(__file__).resolve().parents[1] / "build" / "graph.jsonl"
    if not published.exists():
        pytest.skip("no build present; run 'ekatlas run --project project' first")

    records = [json.loads(line) for line in published.read_text().splitlines()]
    nodes = {record["build_key"] for record in records if record["kind"] == "node"}
    edges = [record for record in records if record["kind"] == "edge"]

    assert nodes, "the graph publishes no molecule records"
    assert edges, "the graph publishes no regulation edges"

    endpoints = {edge["source_build_key"] for edge in edges} | {
        edge["target_build_key"] for edge in edges
    }
    assert endpoints <= nodes, "an edge names a molecule the graph does not publish"

    # Two records may not share a key: a key is what a consumer stores a record
    # under, so two records behind one key are one record with a choice of
    # content. F-35 showed orphans passing every gate; this shows duplicates.
    assert len(nodes) == sum(
        1 for record in records if record["kind"] == "node"
    ), "two node records share a build key"
    assert len({edge["build_key"] for edge in edges}) == len(edges), (
        "two edge records share a build key"
    )

    # A row that states a vocabulary identifier must reach the term record that
    # defines it, or the identifier is a bare string the graph cannot interpret.
    published_terms = {
        key.removeprefix("OBO:") for key in nodes if key.startswith("OBO:")
    }
    stated_terms = {
        edge[field]
        for edge in edges
        for field in ("detection_method_term", "interaction_type_term")
        if edge.get(field) and edge[field] != "unstated"
    }
    assert stated_terms, "no interaction row states a detection-method term"
    assert stated_terms <= published_terms, (
        "an interaction row states a detection-method term the graph does not "
        f"publish: {sorted(stated_terms - published_terms)}"
    )

    # An annotation that states a vocabulary identifier must reach the term record
    # that defines it, the same way an interaction's method does.
    stated_annotation_terms = {
        record["term"]
        for record in records
        if record["kind"] == "node"
        and record["type"] == "annotation"
        and record.get("term")
    }
    assert stated_annotation_terms, "no annotation states a vocabulary term"
    assert stated_annotation_terms <= published_terms, (
        "an annotation states a term the graph does not publish: "
        f"{sorted(stated_annotation_terms - published_terms)}"
    )
