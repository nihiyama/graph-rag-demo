# 003 ALBヘルスチェック失敗で全ターゲットUnhealthy
## 障害イベント
```
2025-01-12T10:32:44Z aws-load-balancer-controller: TargetGroup failed health checks: /healthz returned 404
2025-01-12T10:33:01Z app[api]: GET /healthz 404
```
```
2025-01-12T10:33:05Z alb: Target group has 0 healthy targets
```
- 影響: ALBが全ターゲットをUnhealthyと判定し、外部アクセスが不可。
## 原因
- アプリのヘルスチェックエンドポイント変更後、ALBのヘルスチェックパスを更新していなかった。
## 対応手順
1. 旧エンドポイントを一時的に復旧するか、ALBヘルスチェックパスを修正する。
2. 変更手順にヘルスチェック更新と検証を組み込み、再発防止する。
