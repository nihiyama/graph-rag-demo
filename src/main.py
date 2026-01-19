from __future__ import annotations

import asyncio
from datetime import datetime
from pathlib import Path

import typer

from .config import settings
from .db import create_neo4j_graph
from .graph import build_graph_documents
from .qa import create_qa

app = typer.Typer(help="Graph RAG utilities")
build_app = typer.Typer(help="Build utilities")
app.add_typer(build_app, name="build")


@build_app.command("graph")
def build_graph(
    path: Path = typer.Option(
        ..., "-p", "--path", exists=True, file_okay=False, dir_okay=True
    ),
) -> None:
    """Build a graph data model from markdown documents."""
    graph_documents = asyncio.run(
        build_graph_documents(
            path,
            settings.OPENAI_MODEL,
            settings.OPENAI_API_KEY,
        )
    )
    # neo4j_graph.graphはNeo4jへの接続済みGraphラッパー
    neo4j_graph = create_neo4j_graph()
    neo4j_graph.add_graph_documents(
        graph_documents,
        include_source=True,
        baseEntityLabel=True,
    )
    print("Updating graph model in Neo4j...", datetime.now())
    typer.echo(f"Graph model updated for {len(graph_documents)} documents.")


@build_app.command("vector")
def build_vector() -> None:
    """Build a vector index in Neo4j from graph documents."""
    from .vector import build_vector_store

    # 実行トリガーとして呼び出し、完了ログを出す
    build_vector_store()
    typer.echo("Vector index updated from graph documents.")


@app.command("qa")
def qa(
    question: str = typer.Argument(..., help="Question to ask the graph database"),
    limit: int = typer.Option(
        5, "-l", "--limit", help="Number of top results to return"
    ),
) -> None:
    """Ask a question to the graph database."""
    neo4j_graph = create_neo4j_graph()
    result = asyncio.run(
        create_qa(
            neo4j_graph,
            question=question,
            limit=limit,
        )
    )
    typer.echo("Answer:")
    typer.echo(result)


def main() -> None:
    app()


if __name__ == "__main__":
    main()
