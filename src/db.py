from langchain_neo4j import Neo4jGraph, Neo4jVector
from langchain_openai.embeddings import OpenAIEmbeddings

from .config import settings


def create_neo4j_graph() -> Neo4jGraph:
    return Neo4jGraph(
        url=settings.NEO4J_URI,
        username=settings.NEO4J_USER,
        password=settings.NEO4J_PASSWORD,
        database=settings.NEO4J_DATABASE,
        enhanced_schema=True,
    )


def create_neo4j_vector() -> Neo4jVector:
    return Neo4jVector.from_existing_index(
        OpenAIEmbeddings(
            model=settings.OPENAI_EMBEDDING_MODEL,
            api_key=settings.OPENAI_API_KEY,
        ),
        url=settings.NEO4J_URI,
        username=settings.NEO4J_USER,
        password=settings.NEO4J_PASSWORD,
        database=settings.NEO4J_DATABASE,
        index_name=settings.NEO4j_INDEX_NAME,
    )
