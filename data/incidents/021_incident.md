# 021 Ingressのタイムアウト設定不足で長時間処理が切断
## 障害イベント
```
2025-01-13T09:10:02Z ingress: upstream timed out (110: Connection timed out) while reading response header
2025-01-13T09:10:02Z app[api]: POST /exports 504
```
```
2025-01-13T09:10:05Z client: export request failed after 60s
```
- 影響: エクスポート処理が途中でタイムアウト。
## 原因
- Ingress/ALBのタイムアウトが短く、長時間処理が切断された。
## 対応手順
1. タイムアウト値を一時的に引き上げて復旧する。
2. 長時間処理の非同期化や進捗取得の設計を見直す。
