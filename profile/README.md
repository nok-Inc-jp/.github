<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/nok-signature-h-reversed.svg">
    <img src="assets/nok-signature-h.svg" alt="NOK 株式会社ノック" width="320">
  </picture>
</p>

<p align="center">株式会社ノックは、北海道札幌市のソフトウェア開発会社です。<br>Web・スマホアプリ、組み込み・制御システム、AI・データ活用の開発を行っています。<br>GitHub では、AI を活用した開発を支援する自社ツールを公開しています。</p>

<p align="center">
  <a href="https://nok-inc.jp">Webサイト</a> ·
  <a href="https://github.com/nok-Inc-jp/nok-pipe-in">nok-pipe-in</a> ·
  <a href="https://github.com/nok-Inc-jp/nok-plugins">nok-plugins</a> ·
  <a href="https://nok-inc.jp/recruit">採用情報</a> ·
  <a href="https://nok-inc.jp/contact">お問い合わせ</a>
</p>

## 開発フロー

業務アプリ開発の各工程を、Claude Code のプラグインで支えています。工程の区切りごとに人がレビューし、承認してから次の工程へ進みます。

<!-- flow:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/flow-dark.svg">
  <img src="assets/flow-light.svg" alt="開発フローの図。要件定義（fushin） → 設計（toryo） → 実装（pipe-in・konomi、12/09 更新） → 点検（takumi）。工程の区切りごとに人がレビューする。" width="100%">
</picture>

| 工程 | プラグイン | 内容 | 更新 |
| --- | --- | --- | --- |
| 要件定義 | [fushin](https://github.com/nok-Inc-jp/nok-plugins) | 業務をヒアリングし、要件シートにまとめる | — |
| 設計 | [toryo](https://github.com/nok-Inc-jp/nok-plugins) | 構成・認証・バックアップ・運用を決める | — |
| 実装 | [pipe-in](https://github.com/nok-Inc-jp/nok-pipe-in) | 要件定義から検証までを流す開発パイプライン | **12/09** |
| 実装 | [konomi](https://github.com/nok-Inc-jp/nok-plugins) | 日本語 UI のフロントエンドを一貫して作る | — |
| 点検 | [takumi](https://github.com/nok-Inc-jp/nok-plugins) | セキュリティを点検してレポートする | — |
| その他 | [fude](https://github.com/nok-Inc-jp/nok-plugins) | 原稿をサイト・Zenn・Qiita・note 向けに書き出す | — |
| その他 | [ranbiki](https://github.com/nok-Inc-jp/nok-plugins) | 上位モデルの解き方を下位モデルで再現する | — |
| その他 | [kanna](https://github.com/nok-Inc-jp/nok-plugins) | プラグインのハーネス（スキル・エージェント・フック・eval）を公式の指針と eval の作法で点検し、足りない eval を設計し、費用に上限を置いて下位の… | **12/09** |
| その他 | [koe](https://github.com/nok-Inc-jp/nok-plugins) | プラグインを使っていて気づいたことをその場で声として残し、束ねて知識・Issue・eval のケース候補に振り分ける。MAPE-K の輪で、使うほど知識（回避… | **12/09** |
| その他 | [kenbun](https://github.com/nok-Inc-jp/nok-plugins) | 今ある業務アプリを改修する前の入口。コードを読んで現況（作り・権限・データ・テストの有無）を 1 枚にまとめ、変える所の今の動きをテストに写して、仕様を決める… | **12/09** |
| その他 | [zumen](https://github.com/nok-Inc-jp/nok-plugins) | 仕様を正として作る（仕様駆動開発・SDD）。機能の仕様を要件 ID と受け入れ条件の表にまとめ、タスクに分け、テストを先に書いて実装し、仕様とコードのずれを点… | — |
<!-- flow:end -->

## 開発状況

<!-- activity:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img src="assets/stats-light.svg" alt="開発状況。直近12週にマージした PR は 118 件（公開リポジトリ）。今週は 11 件。今週更新があったリポジトリは 2 件。" width="100%">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/weeks-dark.svg">
  <img src="assets/weeks-light.svg" alt="週ごとにマージした PR の棒グラフ。09/21 の週から今週までの12週分。最も多いのは 10/19 の週の 45 件。" width="100%">
</picture>

<sub>各リポジトリの既定ブランチにマージされた PR の数です（bot によるものを除く）。公開リポジトリのみ集計しています。最終更新 2026-12-10</sub>
<!-- activity:end -->

### 最近の更新

<!-- recent:start -->
- 12/09 · **nok-plugins** · [kenbun 0.1.0：今あるアプリを改修する前の入口（現況メモと、今の動きの写し）](https://github.com/nok-Inc-jp/nok-plugins/pull/24)
- 12/09 · **nok-plugins** · [kanna 0.5.0：Stop フックの証明を時刻と git の状態まで広げ、mutate を並べて流す](https://github.com/nok-Inc-jp/nok-plugins/pull/23)
- 12/09 · **nok-plugins** · [案内ページに zumen（図面）を足す](https://github.com/nok-Inc-jp/nok-plugins/pull/22)
- 12/09 · **nok-pipe-in** · [D0104：検査の道具の写し（tools/kanna\_prove.py）を新しい版にそろえる](https://github.com/nok-Inc-jp/nok-pipe-in/pull/169)
- 12/09 · **nok-plugins** · [site：アイコンを pipe-in のロゴの形にそろえ、案内ページも pipe-in の色に](https://github.com/nok-Inc-jp/nok-plugins/pull/13)
<!-- recent:end -->

## クイックスタート

<details>
<summary>Claude Code にプラグインを追加する</summary>

```bash
/plugin marketplace add nok-Inc-jp/nok-plugins
/plugin install pipe-in@nok-plugins
```

</details>

<details>
<summary>pipe-in で開発パイプラインを動かす</summary>

```bash
git clone https://github.com/nok-Inc-jp/nok-pipe-in.git && cd nok-pipe-in
pip install -e .
pipe-in --project ~/src/myapp --text "ユーザー一覧に CSV 出力ボタンを追加したい"
```

</details>

<sub>このページの図と数字は、GitHub Actions が6時間ごとに更新しています（[実行履歴](https://github.com/nok-Inc-jp/.github/actions/workflows/update-profile.yml)）。</sub>
