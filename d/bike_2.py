# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import csv

def load_data(filepath):
    """
    讀取 CSV 檔案，回傳「每一列都是一個 list」的資料結構。
    rows[0] 是標題列（欄位名稱）
    rows[1:] 才是資料列
    """
    rows = []

    # 優先用 utf-8-sig，如果失敗再用 big5（方便在不同電腦上使用）
    try:
        with open(filepath, 'r', encoding='utf-8-sig', newline='') as f:
            reader = csv.reader(f)
            for row in reader:
                rows.append(row)
    except UnicodeDecodeError:
        with open(filepath, 'r', encoding='big5', newline='') as f:
            reader = csv.reader(f)
            for row in reader:
                rows.append(row)

    return rows


def count_cases_by_year(rows, year):
    """
    計算某一個民國年 (例如 113) 的竊案總數。

    參數：
    - rows: 由 load_data() 回傳的 list，每個元素是一列資料 (list)
    - year: 民國年（int 或 str，例如 113）

    回傳值：
    - 總案件數（int）
    """
    if not rows:
        return 0

    header = rows[0]      # 標題列
    data_rows = rows[1:]  # 資料列

    # 找出「發生日期」這一欄在第幾個位置
    try:
        date_index = header.index('發生日期')
    except ValueError:
        print("找不到『發生日期』這個欄位，請確認 CSV 標題列。")
        return 0

    year_str = str(year)
    count = 0

    for row in data_rows:
        # 避免有不完整的列
        if len(row) <= date_index:
            continue

        date_value = row[date_index]  # 例如 '1130101'
        if date_value.startswith(year_str):
            count += 1

    return count


def analyze_year(filepath, year):
    """
    整合流程：讀檔 → 計算 → 印出結果
    """
    rows = load_data(filepath)
    total = count_cases_by_year(rows, year)
    print(f"{year} 年的竊案總數為：{total} 件")


# 直接執行這個檔案時會跑這裡
if __name__ == "__main__":
    # 這裡請換成你實際的檔案路徑
    filepath = "/Users/hidakaiori/Desktop/20251125_homework/臺北市自行車竊盜點位資訊-UTF8-BOM (1).csv"
    year = 111  # 想查哪一年就改這裡，例如 110、111、112…

    analyze_year(filepath, year)