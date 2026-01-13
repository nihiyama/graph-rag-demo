# 004 Google OAuthのinvalid_clientで認証不能
## 障害イベント
```
2025-01-12T11:01:27Z app[api]: oauth callback error: invalid_client
2025-01-12T11:01:27Z app[api]: GET /auth/google/callback 400
```
```
2025-01-12T11:02:10Z app[api]: oauth: token endpoint returned 401
```
- 影響: Googleログインが全ユーザーで失敗。
## 原因
- Google OAuthクライアントシークレット更新後、Kubernetes Secretの反映が漏れていた。
## 対応手順
1. 正しいシークレットをKubernetes Secretへ反映し、APIを再起動する。
2. シークレット更新の手順化と監視アラートを追加する。
