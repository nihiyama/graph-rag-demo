from typing import Any

from langchain_neo4j import GraphCypherQAChain, Neo4jGraph
from langchain_openai import ChatOpenAI

from .config import settings


async def create_qa(graph: Neo4jGraph, *, question: str, limit: int) -> Any:
    llm = ChatOpenAI(
        temperature=0.0, model=settings.OPENAI_MODEL, api_key=settings.OPENAI_API_KEY
    )
    chain = GraphCypherQAChain.from_llm(
        llm,
        graph=graph,
        top_k=limit,
        allow_dangerous_requests=True,
    )
    res = await chain.ainvoke({"query": question})
    print(res)
    return res["result"]
