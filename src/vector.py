from langchain_neo4j import Neo4jVector
from langchain_openai.embeddings import OpenAIEmbeddings

from .config import settings


def build_vector_store() -> Neo4jVector:
    """Build a vector store in Neo4j from graph documents."""
    return Neo4jVector.from_existing_graph(
        OpenAIEmbeddings(
            model=settings.OPENAI_EMBEDDING_MODEL,
            api_key=settings.OPENAI_API_KEY,
        ),
        url=settings.NEO4J_URI,
        username=settings.NEO4J_USER,
        password=settings.NEO4J_PASSWORD,
        database=settings.NEO4J_DATABASE,
        index_name=settings.NEO4j_INDEX_NAME,
        node_label="Document",
        text_node_properties=["text"],
        embedding_node_property="embedding",
    )
