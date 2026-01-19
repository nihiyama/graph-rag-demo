from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    NEO4J_URI: str = Field("neo4j://localhost:7687", description="Neo4j Bolt URI")
    NEO4J_USER: str = Field("neo4j", description="Neo4j username")
    NEO4J_PASSWORD: str = Field("changeme", description="Neo4j password")
    NEO4J_DATABASE: str = Field("graphrag", description="Neo4j database name")
    NEO4j_INDEX_NAME: str = Field(
        "GraphRAGIndex", description="Neo4j vector index name"
    )
    OPENAI_API_KEY: SecretStr = Field(
        SecretStr("changeme"), description="OpenAI API key"
    )

    OPENAI_MODEL: str = Field("gpt-5-nano", description="OpenAI model name")
    OPENAI_EMBEDDING_MODEL: str = Field(
        "text-embedding-3-small", description="OpenAI embedding model"
    )

    model_config = SettingsConfigDict(case_sensitive=True)


settings = Settings()  # type: ignore
