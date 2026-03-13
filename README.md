# My kitty Setting Memo

## 要件
下記をインストール
- [kitty](https://sw.kovidgoyal.net/kitty/binary/)
- [translate-shell](https://github.com/soimort/translate-shell)

## 入手
```sh
$ cd ~/.config/kitty/
$ git clone https://github.com/rkejrk/rkejrk-kitty-setting.git
```

## welcome message

### ファイル
- ~/.config/kitty/help.txt

    ターミナル起動直後に表示したいメッセージ
- ~/.config/kitty/welcome.sh

    ターミナル起動時に実行するスクリプト


### 設定方法
~/.bashrcに追記
```sh
. ~/.config/kitty/rkejrk-kitty/welcome.sh
```


## 日本語翻訳

### ファイル
- ~/.config/kitty/rkejrk-kitty/translate.py

    ターミナルの内容を翻訳するスクリプト


### 設定方法
~/.config/kitty/kitty.confに追記
```sh
map ctrl+t kitten ~/.config/kitty/rkejrk-kitty/translate.py @first_output
```
#### @first_outputの代わりに利用できるオプション
[こちらのページ](https://sw.kovidgoyal.net/kitty/kittens/custom/#id1)のTypes of input to kittensを確認してください。

    例）
    # text:アクティブウィンドウのプレーンテキスト
    # ansi:アクティブウィンドウの書式設定されたテキスト
    # history:アクティブウィンドウとそのスクロールバックのプレーンテキスト
    # ansi-historysys.stdin.text:アクティブウィンドウのフォーマットされたテキストとそのスクロールバック
    # output:最後に実行したコマンドの出力のプレーンテキスト
    # output-screen:ラップマーカー付きの最後の実行コマンドの出力のプレーンテキスト
    # output-ansi:最後に実行したコマンドの出力のフォーマットされたテキスト
    # selection:現在マウスで選択されているテキスト


# 個人用設定メモ

### テーマ変更
```sh
$ kitten themes 
```

### マーカー・移動
~/.config/kitty/kitty.confに追記
```sh
# markar colors
mark1_foreground red
mark1_background gray
mark2_foreground green
# マーカー作成削除
map f1 create_marker
map f2 remove_marker
map f3 toggle_marker marker-type 1 ■ 2 ls　#固定の検索文字列を検索することもできる
# 以下marker-typeはその1つです:
# text- 単純な部分文字列マッチング
# itext- 大文字と小文字を区別しない部分文字列マッチング
# regex- Python正規表現
# iregex- 大文字と小文字を区別しないPython正規表現
# function- Python ファイルで定義された任意の関数。任意のマーカー関数を参照してください。

# マーカー間の移動
map ctrl+p scroll_to_mark prev
map ctrl+n scroll_to_mark next
```