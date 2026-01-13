# 020 DBマイグレーション未適用でAPIが500
## 障害イベント
```
2025-01-12T17:35:57Z app[api]: sqlalchemy.exc.ProgrammingError: relation "task_labels" does not exist
2025-01-12T17:35:57Z app[api]: POST /labels 500
```
```
2025-01-12T17:36:01Z app[api]: migration version mismatch detected
```
- 影響: 新機能のAPIが500で失敗。
## 原因
- 新機能リリース時にDBマイグレーションの適用が漏れた。
## 対応手順
1. 対象マイグレーションを適用し、APIを再起動する。
2. デプロイ手順にマイグレーション確認を組み込む。
