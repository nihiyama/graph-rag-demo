# 030 フロントエンド環境変数の誤設定でAPI向き先が不正
## 障害イベント
```
2025-01-13T13:00:18Z app[frontend]: API_BASE_URL set to https://api-staging.example.com
2025-01-13T13:00:19Z browser: GET https://api-staging.example.com/tasks 401
```
```
2025-01-13T13:00:25Z ingress: requests from production frontend to staging api
```
- 影響: 本番フロントからのAPI呼び出しが失敗。
## 原因
- フロントエンドの環境変数が誤ってステージング向きになっていた。
## 対応手順
1. 正しいAPIエンドポイントに修正し、再デプロイする。
2. 環境変数の検証とデプロイ前チェックを追加する。
