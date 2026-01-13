# AGENTS.md

## Project OverView

Graph RAGのデモをするためのプロジェクトです。Graph RAGを構築するための流れを本リポジトリでまとめます。  
クラウドインフラや金融・製造業などのシステム運用現場では、サービスリクエストやインシデントに迅速かつ的確に対応するため、大量の手順書・FAQ・過去の障害記録といったナレッジを活用する目的でGraph RAGの導入を考えます。  
本プロジェクトではAWS EKS上に構築されたToDoアプリケーションの運用を支えるためのGraph RAGの構築を実施します。  
Graph RAGアプリケーション自体はユーザーからの問い合わせに対して、最適な手順を生成するものです。問い合わせはコマンドラインで受け付けます。  

### About Todo Application

#### System Context

- AWS EKS を利用して構築されている。
- DatabaseにはAuroraを利用。
- インターネット公開されている。
- アプリケーションはVue.js / FastAPIで開発されている。

#### Specification

- ユーザーごとにアカウントを持つ
- GoogleやGitHubを利用した多要素認証を持つ
- ToDoアプリケーションとしては`Trello`と同じ機能を持つと仮定する。

## Repository Structure

- ソースコードは`src`配下に作成します。
- GraphRAGの元となるデータは`data`に作成します。

```
.
├── .codex/                   # codex settings
├── .devcontainer/            # Dev Container settings (reproducible dev env)
├── .github/                  # Copilot settings
├── .tasks/                   # Task-related configs/scripts (if used)
├── AGENTS.md                 # This file
├── LICENSE                   
├── data                      # data for Graph RAG
├── src                       # application source code
├── README.md                 # Graph RAG running settings
└── Taskfile.yaml             # Task runner entry (if using go-task)
```

## Setup & Build

- 要件
    - Python: 3.13
    - LangChain: v1.0以上
    - Neo4j: コンテナで構築。最新(ただしlatestタグはNG)を利用
    - Typer: コマンドライン実行で利用。最新を利用
- 開発をするためのフロー
    - パッケージインストール: `uv add <package name>`
    - neo4j起動: `task dcoker:up`
    - グラフRAGデータセットアップ: `task app:setup`
    - アプリ起動: `task app:run`

## Rules for Development

### Instructions

- ソースコードは人間が理解しやすいように細かい部品のようにすること
- 他のコードがある場合、他のコードと作成方針を合わせること
- 何をやっているか、なぜやっているか、なぜやらないかがわかるようにコードコメントを残すこと
- ライブラリは最新のドキュメントを参考にすること、特に公式ドキュメントを重要視すること
- コマンドはTyperを利用すること
- アプリケーションの実行には`task`コマンドを利用すること
    - 必要な場合は`task`コマンドや`.env`に追加すること
- 使用方法が固まったら`README.md`に手順を追加すること
- Graph RAGに追加するデータは`data`に追加すること
- エージェント開発には`Serena MCP`を利用すること

### Permissions

- 全てのコマンドは実行して問題ないです。
- ただし、以下のコマンドは確認を取るようにしてください。 
  - ファイルの削除が発生する場合。
  - 外部ネットワークに通信してデータをPostする場合
