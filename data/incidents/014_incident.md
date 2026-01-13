# 014 タスクボードの並び替えが反映されない
## 障害イベント
```
2025-01-12T15:02:09Z app[api]: UPDATE tasks SET position=? WHERE id=? failed: deadlock detected
2025-01-12T15:02:09Z app[api]: PATCH /boards/123/reorder 409
```
```
2025-01-12T15:02:12Z aurora: ERROR: deadlock detected
```
- 影響: 並び替え操作が失敗し、UIで反映されない。
## 原因
- 並び替え処理の更新順序が不安定でデッドロックが発生した。
## 対応手順
1. リトライで一時的な失敗を吸収するよう設定する。
2. 更新順序の固定化と必要なインデックス追加を行う。
