# Graph RAG Demo

## Graphデータモデル作成

`data`配下などのMarkdownドキュメントをNeo4jへ登録します。

```bash
task app:ingest -- data
```

### 環境変数
- `NEO4J_URI` (default: `bolt://localhost:7687`)
- `NEO4J_USER` (default: `neo4j`)
- `NEO4J_PASSWORD` (default: `neo4j`)

## GraphRAG: ドキュメントからグラフ生成

LangChainのLLMGraphTransformerを使って、Markdownからグラフデータモデルを生成します。

```bash
# 変更分のみ反映
task app:build-graph -- data

# すべて再生成
task app:build-graph -- --force data
```

### 環境変数
- `OPENAI_API_KEY` (required)
- `OPENAI_MODEL` (default: `gpt-4o-mini`)
