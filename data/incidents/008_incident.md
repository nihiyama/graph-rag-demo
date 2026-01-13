# 008 Auroraフェイルオーバーで書き込み失敗
## 障害イベント
```
2025-01-12T12:30:04Z app[api]: psycopg2.OperationalError: server closed the connection unexpectedly
2025-01-12T12:30:04Z app[api]: POST /tasks 500
```
```
2025-01-12T12:30:10Z aurora: Failover completed, new writer available
```
- 影響: 一時的に書き込み系APIが失敗。
## 原因
- Auroraの自動フェイルオーバーで一時的に書き込みエンドポイントが切り替わった。
## 対応手順
1. 失敗をリトライで吸収できるようアプリ側の再試行を有効化する。
2. フェイルオーバー発生時の通知と運用手順を整備する。
