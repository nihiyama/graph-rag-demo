# 017 NetworkPolicyによりAurora接続が遮断
## 障害イベント
```
2025-01-12T16:20:33Z app[api]: psycopg2.OperationalError: could not connect to server: Connection timed out
2025-01-12T16:20:33Z app[api]: POST /tasks 500
```
```
2025-01-12T16:20:35Z kubectl describe networkpolicy: default-deny applied in namespace
```
- 影響: DB接続が遮断され、書き込みが失敗。
## 原因
- 誤って適用したNetworkPolicyでAuroraへの通信が遮断された。
## 対応手順
1. Auroraへの通信を許可するNetworkPolicyを追加し、疎通を確認する。
2. 変更適用前の接続テストとレビュー手順を強化する。
