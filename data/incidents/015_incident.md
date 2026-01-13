# 015 Auroraストレージ逼迫による性能低下
## 障害イベント
```
2025-01-12T15:30:55Z cloudwatch: FreeStorageSpace < 10%
2025-01-12T15:31:10Z app[api]: GET /tasks 200 4200ms
```
```
2025-01-12T15:31:12Z aurora: I/O latency increased due to low free storage
```
- 影響: API応答が大幅に遅延。
## 原因
- 監査ログや古いデータの蓄積でストレージ容量が逼迫した。
## 対応手順
1. 不要データの削除とログのアーカイブで空き容量を確保する。
2. ストレージ使用量の監視と定期クリーンアップを設定する。
