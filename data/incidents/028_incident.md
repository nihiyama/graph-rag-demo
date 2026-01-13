# 028 S3署名URLの期限短すぎで添付取得失敗
## 障害イベント
```
2025-01-13T12:05:12Z app[api]: presigned url expired
2025-01-13T12:05:12Z app[api]: GET /attachments/123 403
```
```
2025-01-13T12:05:20Z client: failed to download attachment
```
- 影響: 添付ファイルのダウンロードが失敗。
## 原因
- 署名URLの有効期限が短く、利用前に失効した。
## 対応手順
1. 署名URLの有効期限を延長し、再発を抑える。
2. 期限設計と再発行フローを整備する。
