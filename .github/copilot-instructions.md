# copilot-instructions.md

---

## データロード

Copilot, generate a Python function to read .txt/Markdown files in a directory,

parse GraphRAG task metadata (id, title, category, steps),

and return structured Python dictionaries with validation.



Copilot, add detailed logging and error handling for the file loader.

---

## Neo4j Ingestion

Copilot, produce a function to connect to Neo4j using environment variables

and batch insert nodes and relationships (Task, Step, Category, BELONGS_TO, HAS_STEP).



Copilot, create utility to detect duplicates and skip them in Neo4j ingestion.

---

## LangChain GraphRAG Chain

Copilot, create a LangChain GraphCypherQAChain using Neo4jGraph

that takes a natural language question and returns a Cypher-based answer.



Copilot, annotate prompts with example pairs for GraphRAG QA generation.

---

## Evaluation & Testing

Copilot, generate pytest test cases for

- Ingestion correctness

- Graph relationships correctness

- Query/Response Validation

---

## Code Quality & DevOps

Copilot, generate a GitHub Actions workflow to run tests on push & pull requests.



Copilot, produce linting and pre-commit hooks instructions for Python.
