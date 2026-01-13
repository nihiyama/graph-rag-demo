# 011 ImagePullBackOffで新規Pod起動失敗
## 障害イベント
```
2025-01-12T13:45:12Z kubelet[1234]: Failed to pull image "123456789012.dkr.ecr.ap-northeast-1.amazonaws.com/todo-api:1.8.0"
2025-01-12T13:45:12Z kubelet[1234]: Error response from daemon: pull access denied
```
```
2025-01-12T13:45:20Z kubectl describe pod: ImagePullBackOff
```
- 影響: 新規Podが起動せず、スケールアウトができない。
## 原因
- ノードIAMロールにECR取得権限がなく、イメージ取得に失敗した。
## 対応手順
1. ノードIAMロールへECR取得権限を付与し、再デプロイする。
2. 権限の事前チェックとデプロイ手順を見直す。
