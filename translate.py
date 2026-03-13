import sys
from kitty.boss import Boss
from kittens.tui.handler import result_handler

def main(args: list[str]) -> str:
    return sys.stdin.read()

@result_handler(type_of_input='text')
def handle_result(args: list[str], stdin: str, target_window_id: int, boss: Boss) -> None:
    w = boss.window_id_map.get(target_window_id)
    if w is None:
        return
    
    option_str = '\n\n [Options]\n'
    option_str += '1.訳文を読み上げ\n'
    option_str += '2.原文を読み上げ\n'
    option_str += '3.終了\n'
    trans_format = 'trans :ja -b {option} "{origin}"'

    # 画面に表示するためのコマンドを実行
    boss.call_remote_control(
        w,
        (
            'launch',
            '--type=window',
            '--title', 'stdin-output',
            '--wait-for-child-to-exit=yes',
            # '--hold=yes',#debug用
            '--env', f'KITTY_STDIN_DATA={stdin}',
            'sh', '-c', 
            'echo "$KITTY_STDIN_DATA"'
            + ' | xargs -L 10 -0' # 10行ごとに分ける
            + ' | xargs -I {} -0 trans :ja -b "{}"; ' # 文字列を"で囲んで引数として渡す
            + 'read -r -p "Enterを押して終了..." _; '
            # 音声読み上げオプション
            # + f'read -p "{option_str}" res;'
            # Case文
            # + ' case "$res" in'
            # + '  [1]*) echo "1.訳文を読み上げ"; trans :ja -p "$KITTY_STDIN_DATA"; read -r _; ;; '
            # + '  [2]*) echo "2.原文を読み上げ"; trans :ja -speak "$KITTY_STDIN_DATA"; read -r _; ;; '
            # + '  *) echo "終了します"; ;; '
            # + ' esac; '
        ),
    )

