# AGENTS.md — 流星のロックマン2 攻略まとめサイト（`chipcom.org/ryusei2/`）

このリポジトリでコンテンツ作成・改修・PR作成を行う際の共通ガイドラインです。

## 1. コンテンツ制作・著作権ポリシー（厳守）
- **外部攻略サイトからの転載・コピー・スクレイピングは厳禁**。
- 新規ページや追記は、**本リポジトリ内の既存データベース（`content/docs/` 配下）および公式情報**のみを根拠に作成する。
- ゲーム内の未確認な数値・セリフ・マップの親子接続関係などを推測で補完・捏造しない。

## 2. サイト構成・技術仕様
- **構成**: Hugo（`hugo-book` テーマ）＋ Cloudflare Workers Static Assets（`wrangler.jsonc` / `src/index.ts`）
- **ブランドアクセント色**: `--sf-accent: #047857`（エメラルド緑）
- **マップ逆引きページの再生成**:
  - `content/docs/マップ/` 配下の全7地域ページおよび SVG 接続図は `scripts/generate-maps.py` で自動生成している。
  - エリア別のウイルス・ボス・アイテム・ショップ・サブイベント等の表を更新したら、リポジトリルートから `python3 scripts/generate-maps.py` を再実行して同期する。
- **テーブル絞り込み＆チェックリストUI**:
  - `static/js/table-tools.js` はフロントマターの `tableTools: "filter"` または `tableTools: "checklist"` で有効化される。
- **関連攻略リンク**:
  - `layouts/partials/related-nav.html` は `.File.Path` に基づきカテゴリ別の関連ページを常に6件表示する。
- **構造化データ（JSON-LD）と `noindex`**:
  - `layouts/partials/seo-schema.html` で `WebSite` / `Article`（`about: VideoGame` 付き） / `BreadcrumbList` / `FAQPage` / `ItemList` を出力する。
  - `noindex: true` を設定したページは、`sitemap.xml` および JSON-LD の両方から自動除外される仕組みを維持する。
  - `FAQPage` のフロントマター `faq:` は、必ず同一ページ本文の可視 Q&A と内容を一致させる（Google 構造化データガイドライン準拠）。

## 3. Hugo / Goldmark の注意点
- **生 HTML ブロックの直後は必ず空行を入れる**（`<div class="sf-area-badges">...</div>` 等の直後に空行がないと後続 Markdown が生出力される）。
- **ディレクトリ名・`slug` に中黒（`・`）を使わない**（Hugo が URL から削るため、ハイフン `-` を使う）。
- **ファイル名・ディレクトリ名は Unicode NFC 正規化を保つ**（macOS の NFD 濁点分離に注意）。
- **フロントマターの `date` / `lastmod` に未来時刻を指定しない**（未来時刻のページは Hugo ビルドでサイレント除外される）。
- **内部リンクはポータブル形式（`docs/...`）を使う**（`/docs/...` の先頭スラッシュはサブパス `/ryusei2/` が抜ける原因になる）。

## 4. 変更後の必須検証
```bash
hugo --minify --cleanDestinationDir --enableGitInfo=false
npm test
npm run typecheck
```
- ビルド後の `public/` でリンク切れ・アンカー切れ・生 Markdown 残存・不正 JSON-LD が 0 件であることを確認する。

## 5. Git / PR 運用ルール
- **ブランチ名・コミット・PR タイトル／本文に「フェーズ1」「Phase」等の連番フェーズ表記を使わない**。
- 目的の異なる変更や未使用 CSS を1つの PR に混ぜない（用途ごとに PR を分ける）。
- `.DS_Store` や `.idea/` をコミットしない（`git add .` を使わず対象ファイルを明示してステージする）。
- マージはユーザー承認後に `--merge --delete-branch` で行う。

## 6. 本番運用・クローラー設定の注意点（Cloudflare / Search Console）
- **Cloudflare の Bot / AI Crawl Control で `bot_management.ai_training` を `"block"` にしない**（`"disallow"` または `"disabled"` を維持する）。
  - `"block"` にすると Cloudflare のマネージドルール（`Block AI training crawlers`）により、正規の Googlebot・Bingbot・Applebot・`/ads.txt`・全 `sitemap.xml` が HTTP 403 でブロックされる。
  - `"disallow"`（`cf_robots_variant: "policy_only"`）を維持すれば、`robots.txt` での AI 学習拒否（`Content-Signal` / `Disallow`）を保ったまま検索クローラーの巡回を守れる。
- **Google Search Console でサイトマップが取得エラーになった場合**は、ライブテストの結果だけでなく、サイトマップ詳細画面の HTTP ステータスと Cloudflare Security Events（Googlebot の ASN `15169` や `sitemap` 向け 403）を確認する。
