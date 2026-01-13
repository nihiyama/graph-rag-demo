# 002 Aurora接続数上限到達でログイン失敗
## 障害イベント
```
2025-01-12T10:05:18Z app[api]: sqlalchemy.exc.OperationalError: (psycopg2.OperationalError) FATAL:  too many connections
2025-01-12T10:05:18Z app[api]: POST /auth/login 500
```
```
2025-01-12T10:05:20Z aurora: FATAL: remaining connection slots are reserved for non-replication superuser connections
```
- 影響: ログインとAPI呼び出しが500で失敗。
## 原因
- 接続プール設定の不整合とコネクションリークにより、Auroraの最大接続数を使い切った。
## 対応手順
1. 影響Podを順次再起動し、リークを解消して接続数を回復させる。
2. 接続プールの上限とタイムアウトを見直し、監視を追加する。
