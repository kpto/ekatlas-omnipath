"""The project compiles and the graph builds end to end."""

from __future__ import annotations

import json

from ekatlas import compile, create_blueprint, execute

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


def test_the_graph_builds_and_publishes_a_connected_graph(tmp_path) -> None:
    report = execute(
        compile_project(),
        output_directory=tmp_path,
        toolchain=workflow_declaration.toolchain,
    )

    assert report.succeeded

    published = tmp_path / "graph.jsonl"
    assert published.exists(), "the file target published no graph"

    records = [json.loads(line) for line in published.read_text().splitlines()]
    nodes = {record["build_key"] for record in records if record["kind"] == "node"}
    edges = [record for record in records if record["kind"] == "edge"]

    assert nodes, "the graph publishes no molecule records"
    assert edges, "the graph publishes no regulation edges"

    endpoints = {edge["source_build_key"] for edge in edges} | {
        edge["target_build_key"] for edge in edges
    }
    assert endpoints <= nodes, "an edge names a molecule the graph does not publish"
