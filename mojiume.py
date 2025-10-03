import sys

def main(input_file: str, fill_char: str, fill_count: int):
    # ファイルを読み込み
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    # 最長の行の長さを取得
    max_length = max(len(line.rstrip('\n')) for line in lines)
    # 各行を指定された文字で埋める
    for line in lines:
        line = line.rstrip('\n')
        line += " "
        line += fill_char * (max_length + fill_count - len(line) + 1)
        print(line)
    return

if __name__ == "__main__":
    args = sys.argv
    if len(args) != 4:
        print("Usage: python mojiume.py <入力するファイル> <文字埋めする文字> <文字めする文字数>")
        sys.exit(1)
    input_file = args[1]
    fill_char = args[2][0]
    fill_count = int(args[3])
    main(input_file, fill_char, fill_count)
    sys.exit(0)