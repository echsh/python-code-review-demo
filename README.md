# Library Fee Calculator

図書館の延滞料金を計算する小さなPythonパッケージです．

このリポジトリは，Pull Requestを使ったコードレビュー演習用です．

## 開発環境

```bash
python -m venv .venv
source .venv/bin/activate      # Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install -e ".[dev]"
pytest
```

## レビュー演習

`feature/tiered-fee-and-student-discount` ブランチを `main` に向けて
Pull Requestにしてください．

レビューでは，実装だけでなく，仕様，テスト，責務，読みやすさも確認します．

- コメントは最大3件
- 各コメントを `必須修正`，`提案`，`質問` のいずれかに分類
- 問題点だけでなく，理由と具体的な修正案を書く
- 最後に `Approve` または `Request changes` を選ぶ
