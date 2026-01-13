# 029 バックアップジョブ失敗で復旧点が欠落
## 障害イベント
```
2025-01-13T12:30:41Z backup-job: failed to create snapshot: AccessDenied
2025-01-13T12:30:41Z cloudwatch: BackupFailure alarm triggered
```
```
2025-01-13T12:30:50Z app[ops]: latest restore point not found
```
- 影響: 直近の復旧点がなく、復旧時間が延長。
## 原因
- バックアップ用IAM権限が変更され、スナップショット作成が失敗した。
## 対応手順
1. バックアップ権限を修復し、手動でスナップショットを作成する。
2. 権限変更のレビューとバックアップ監視を強化する。
