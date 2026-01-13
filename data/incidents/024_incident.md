# 024 PodのReadiness失敗で新バージョンに切り替わらない
## 障害イベント
```
2025-01-13T10:25:18Z kubelet[1234]: Readiness probe failed: HTTP probe failed with statuscode: 500
2025-01-13T10:25:19Z deployment-controller: waiting for rollout to finish
```
```
2025-01-13T10:25:30Z app[api]: dependency check failed: redis unavailable
```
- 影響: ロールアウトが停止し、新バージョンが反映されない。
## 原因
- 依存サービスへのヘルスチェックが厳しすぎ、Readinessが通らなかった。
## 対応手順
1. Readiness条件を見直し、必要な依存のみに限定する。
2. ロールアウト監視を追加し、停止時に即時検知できるようにする。
