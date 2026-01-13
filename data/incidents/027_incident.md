# 027 WAFルール誤検知でAPIがブロック
## 障害イベント
```
2025-01-13T11:40:03Z waf: BLOCK rule SQLi matched on /tasks/search
2025-01-13T11:40:03Z alb: 403 Forbidden
```
```
2025-01-13T11:40:05Z app[frontend]: search request blocked by WAF
```
- 影響: 検索APIが403で利用不可。
## 原因
- WAFのルールが検索クエリをSQLiと誤検知した。
## 対応手順
1. 該当ルールの除外設定を行い、影響を解消する。
2. ルール変更の検証環境でのテストを追加する。
