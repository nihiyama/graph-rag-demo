# 005 GitHub MFA連携のトークン期限切れ
## 障害イベント
```
2025-01-12T11:20:09Z app[api]: GitHub OAuth error: 401 Bad credentials
2025-01-12T11:20:09Z app[api]: GET /auth/github/callback 401
```
```
2025-01-12T11:20:10Z app[api]: token exchange failed: invalid or expired token
```
- 影響: GitHubログインが失敗し、認証できない。
## 原因
- GitHub OAuthアプリのトークン期限切れにより、トークン交換が失敗した。
## 対応手順
1. GitHub側で新しいトークンを発行し、Kubernetes Secretを更新する。
2. トークン期限の監視とローテーション手順を整備する。
