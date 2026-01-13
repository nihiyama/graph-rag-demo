# 018 PodがPendingのまま起動しない
## 障害イベント
```
2025-01-12T16:45:08Z scheduler: 0/3 nodes are available: 3 Insufficient cpu
2025-01-12T16:45:10Z kubectl get pods: api-7b9f7f9b6c-9k8hz Pending
```
```
2025-01-12T16:45:20Z hpa-controller: unable to scale up due to pending pods
```
- 影響: 新規Podが起動せず、処理能力が不足。
## 原因
- CPUリクエストが過大で、ノードにスケジュールできなかった。
## 対応手順
1. 一時的にノードグループをスケールアウトする。
2. リソースリクエストを適正化し、再デプロイする。
