# 016 Kubernetes APIの429でデプロイ失敗
## 障害イベント
```
2025-01-12T15:55:41Z deployment-controller: Error updating deployment: Too Many Requests
2025-01-12T15:55:41Z kubectl apply: error: server returned HTTP 429
```
```
2025-01-12T15:55:45Z controller-manager: client-side throttling, backing off
```
- 影響: デプロイが失敗し、更新が止まる。
## 原因
- 監視/コントローラがAPIサーバーに過剰なリクエストを送信していた。
## 対応手順
1. 該当コンポーネントのリクエスト頻度を下げ、スロットリングを回避する。
2. APIサーバーの負荷状況を監視し、必要ならスケールを検討する。
