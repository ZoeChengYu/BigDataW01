import unicodedata

def get_visual_width(text):
    """
    計算字串的視覺寬度：
    中文字計為 2，英文字母/數字計為 1。
    """
    width = 0
    for char in text:
        # 使用 unicodedata 判斷字元是否為全形 (Wide) 或 Fullwidth
        if unicodedata.east_asian_width(char) in ('W', 'F'):
            width += 2
        else:
            width += 1
    return width


def draw_text_box():
    # 提示使用者輸入
    msg = input("請輸入一串文字：")
    
    # 計算視覺總寬度
    total_width = get_visual_width(msg)
    
    # 建立上下框線 (使用 '-' 符號)
    border = "+" + "-" * total_width + "+"
    
    # 輸出結果
    print(border)
    print(f"|{msg}|")
    print(border)

# 執行函式
if __name__ == "__main__":
    draw_text_box()