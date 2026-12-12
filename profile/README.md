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
  <img src="assets/flow-light.svg" alt="開発フローの図。要件定義（なし） → 設計（なし） → 実装（なし） → 点検（なし）。工程の区切りごとに人がレビューする。" width="100%">
</picture>

| 工程 | プラグイン | 内容 | 更新 |
| --- | --- | --- | --- |
<!-- flow:end -->

## 開発状況

<!-- activity:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img src="assets/stats-light.svg" alt="開発状況。直近12週にマージした PR は 94 件（公開リポジトリ）。今週は 3 件。今週更新があったリポジトリは 1 件。" width="100%">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/weeks-dark.svg">
  <img src="assets/weeks-light.svg" alt="週ごとにマージした PR の棒グラフ。09/21 の週から今週までの12週分。最も多いのは 10/19 の週の 45 件。" width="100%">
</picture>

<sub>各リポジトリの既定ブランチにマージされた PR の数です（bot によるものを除く）。公開リポジトリのみ集計しています。最終更新 2026-12-12</sub>
<!-- activity:end -->

### 最近の更新

<!-- recent:start -->
- 12/09 · **nok-pipe-in** · [D0104：検査の道具の写し（tools/kanna\_prove.py）を新しい版にそろえる](https://github.com/nok-Inc-jp/nok-pipe-in/pull/169)
- 12/09 · **nok-pipe-in** · [外の命令にあるフックを証明に入れ、道具の写しの確かめを CI に足す（D0104）](https://github.com/nok-Inc-jp/nok-pipe-in/pull/168)
- 12/04 · **nok-pipe-in** · [実行パネルの進む動きとやり直しの見せ方を設定で選び、点滅をなくして止めるボタンと読み上げを足す（D0102）](https://github.com/nok-Inc-jp/nok-pipe-in/pull/163)
- 11/20 · **nok-pipe-in** · [antenna の回が、公式の文書が根拠の小さな変更だけを自分で main に入れる（D0101）](https://github.com/nok-Inc-jp/nok-pipe-in/pull/158)
- 11/14 · **nok-pipe-in** · [プラグインの eval の採点の取りこぼしを直し、見本と残した記録への当て直しと haiku のラウンドで確かめる（D…](https://github.com/nok-Inc-jp/nok-pipe-in/pull/154)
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
