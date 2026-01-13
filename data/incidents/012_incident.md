# 012 ConfigMap更新が反映されず旧設定で起動
## 障害イベント
```
2025-01-12T14:10:08Z app[api]: Using config value AUTH_CALLBACK_URL=https://old.example.com
2025-01-12T14:10:10Z kubectl get configmap: updated at 14:05
```
```
2025-01-12T14:10:15Z app[api]: GET /auth/google/callback 400
```
- 影響: 認証コールバックが失敗。
## 原因
- ConfigMap変更後にDeploymentのローリング更新が行われず、古い設定のまま稼働していた。
## 対応手順
1. Deploymentをロールアウト再起動し、ConfigMap変更を反映させる。
2. ConfigMap変更時に自動で再デプロイする仕組みを追加する。
