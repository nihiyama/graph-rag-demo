# 006 FastAPI PodのOOMKillで断続的な500
## 障害イベント
```
2025-01-12T11:45:33Z kubelet[1234]: Container api was OOMKilled
2025-01-12T11:45:34Z app[api]: GET /boards 500
```
```
2025-01-12T11:45:36Z kubectl describe pod: Last State: Terminated Reason: OOMKilled
```
- 影響: 一部APIが断続的に500を返却。
## 原因
- 大量データ取得エンドポイントでページネーションがなく、メモリ使用量が増大した。
## 対応手順
1. 影響Podを再起動し、必要に応じて一時的にレプリカ数を増やす。
2. ページネーションを実装し、リソース制限を再設定する。
