from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Iterable

from langchain_community.graphs.graph_document import GraphDocument as LCGraphDocument
from langchain_core.documents import Document
from langchain_experimental.graph_transformers import LLMGraphTransformer
from langchain_neo4j.graphs.graph_document import GraphDocument
from langchain_openai import ChatOpenAI
from pydantic import SecretStr


def _iter_markdown_files(root: Path) -> Iterable[Path]:
    # 指定パス配下のMarkdownのみを対象にする
    for path in root.rglob("*.md"):
        if path.is_file():
            yield path


def _load_markdown_documents(root: Path) -> list[Document]:
    # ファイル単位でDocumentを構築し、Graph変換の単位を揃える
    documents: list[Document] = []
    for path in _iter_markdown_files(root):
        content = path.read_text(encoding="utf-8")
        documents.append(Document(page_content=content, metadata={"path": str(path)}))
    return documents


def _convert_to_neo4j_graph_documents(
    graph_documents: list[LCGraphDocument],
) -> list[GraphDocument]:
    return [GraphDocument(**e.model_dump()) for e in graph_documents]


async def build_graph_documents(
    root: Path, model: str, api_key: SecretStr
) -> list[GraphDocument]:
    # Markdownを読み込み、LLMGraphTransformerでGraphドキュメントを生成する
    print("Loading markdown documents...", datetime.now())
    documents = _load_markdown_documents(root)
    print(f"{len(documents)} documents loaded.", datetime.now())
    llm = ChatOpenAI(temperature=0.0, model=model, api_key=api_key)
    transformer = LLMGraphTransformer(llm=llm)
    graph_documents = await transformer.aconvert_to_graph_documents(documents)
    print("Graph documents built.", datetime.now())
    return _convert_to_neo4j_graph_documents(graph_documents)
