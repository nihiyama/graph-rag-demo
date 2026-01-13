# 022 Auroraのパラメータ変更でクエリが遅延
## 障害イベント
```
2025-01-13T09:35:11Z aurora: parameter group applied: work_mem=4MB
2025-01-13T09:36:02Z app[api]: GET /search 200 5600ms
```
```
2025-01-13T09:36:10Z aurora: temporary files created for sorting
```
- 影響: 検索APIのレスポンスが大幅に遅延。
## 原因
- パラメータ変更でメモリが不足し、ソートがディスクに退避した。
## 対応手順
1. 影響パラメータをロールバックし、性能を回復する。
2. パラメータ変更時の性能検証と適用手順を整備する。
