[English](README.md) | [日本語](README.jp.md)

# 線画抽出

画面をリアルタイムで連続的にキャプチャし、線画を抽出します。マウスカーソルは○で表示されます。適用する関数(sobel_operator)を変更したり、パラメータを調整したりして楽しんでください。

https://github.com/user-attachments/assets/eb600ec5-6da0-4971-b84a-9528549af17f

※色や質感の情報を遮断し、形状の参考資料を探すために作成しました。

## Windows実行例 (開発者向け)

1. [このリンク](https://learn.microsoft.com/ja-jp/windows/python/scripting)に従って、PythonとGitをインストールしてください。
2. Git Bashを開き、次のコマンドを実行してください。

```bash
git clone https://github.com/nut753908/extract-line-drawing.git
cd extract-line-drawing

python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt

python sample.py # 停止するには「q」を押してください。

deactivate
```
