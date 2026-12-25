<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/nok-signature-h-reversed.svg">
    <img src="assets/nok-signature-h.svg" alt="NOK 株式会社ノック" width="320">
  </picture>
</p>

<p align="center">株式会社ノックは、北海道札幌市のソフトウェア開発会社です。<br>Web・スマホアプリ・組み込みの開発と、AI を業務に生かすお手伝いをしています。<br>GitHub では、AI を使った開発を支える自社ツールを公開しています。</p>

<p align="center">
  <a href="https://www.nok-inc.jp">Webサイト</a> ·
  <a href="https://www.nok-inc.jp/services">サービス</a> ·
  <a href="https://www.nok-inc.jp/recruit">採用情報</a> ·
  <a href="https://www.nok-inc.jp/contact">お問い合わせ</a>
</p>

## 事業内容

| サービス | 内容 |
| --- | --- |
| Web・アプリ・組み込みの開発 | AI エージェントを使い、Web・スマホ・組み込みのソフトウェアを短い期間で開発します。 |
| AI 活用の相談 | 業務のどこに AI を使い、どこを人が判断するかを一緒に決めます。 |
| AI アシスタントの開発 | 問い合わせ対応や書類づくりを手伝う AI を、最後の判断を人に残す形で作ります。 |
| 技術者の支援 | 組み込みから Web まで、お客さまの開発チームで設計から試験までを担当します。 |

## 公開しているツール

### [pipe-in](https://github.com/nok-Inc-jp/nok-pipe-in)

要件メモから、要件定義 → 設計 → テスト先行 → 実装 → 検証 を Claude で順に進める開発パイプラインです。段の区切りごとに止まり、人が確かめて承認してから次へ進みます。

<details>
<summary>試す</summary>

```bash
git clone https://github.com/nok-Inc-jp/nok-pipe-in.git && cd nok-pipe-in
pip install -e .
pipe-in --project ~/src/myapp --text "ユーザー一覧に CSV 出力ボタンを追加したい"
```

Claude Code のプラグインとしても入れられます。

```text
/plugin marketplace add nok-Inc-jp/nok-pipe-in
/plugin install pipe-in@pipe-in
```

段ごとに Claude を呼ぶので、利用料がかかります。必要なものや注意は [pipe-in の README](https://github.com/nok-Inc-jp/nok-pipe-in#すぐ試す) にあります。

</details>

## 最近の取り組み

- **2026年12月:** pipe-in の VSCode 拡張で、実行パネルの動き方を設定で選べるようにしました。点滅をなくし、止めるボタンと読み上げにも対応しています。
- **2026年12月:** pipe-in の安全のしくみ（危ない操作を止めるフック）を、テストと自動チェックで確かめる範囲を広げました。
- **2026年11月:** 中小企業向けと個人向けのサイバー対策、なりすましメール対策（SPF・DKIM・DMARC）の解説を[サイトのお知らせ](https://www.nok-inc.jp/news)に載せました。
- **2026年11月:** 世界のセキュリティ事件を地図で見られるページを作りました（[お知らせ](https://www.nok-inc.jp/news/2026-11-cyber-incident-map)）。

## 開発状況

<!-- activity:start -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img src="assets/stats-light.svg" alt="開発状況。直近12週にマージした PR は 112 件（公開リポジトリ）。今週は 12 件。今週更新があったリポジトリは 2 件。" width="100%">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/weeks-dark.svg">
  <img src="assets/weeks-light.svg" alt="週ごとにマージした PR の棒グラフ。10/05 の週から今週までの12週分。最も多いのは 10/19 の週の 45 件。" width="100%">
</picture>

<sub>各リポジトリの既定ブランチにマージされた PR の数です（bot によるものを除く）。公開リポジトリのみ集計しています。最終更新 2026-12-25</sub>
<!-- activity:end -->

<sub>このページの数字とグラフは、GitHub Actions が6時間ごとに更新しています。</sub>
