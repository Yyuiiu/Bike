import csv

# 1. 讀取 CSV 檔案
def read_csv_file(filepath):
    data = []
    try:
        with open(filepath, "r", encoding="utf-8-sig",newline='') as f:
            reader = csv.reader(f)
            for row in reader:
                data.append(row)
    except UnicodeDecodeError:
        with open(filepath,"r",encoding="big5",newline="") as f:
            reader=csv.reader(f)
            for row in reader:
                data.append(row)
        return data

# 2. 過濾 "盜" 案件
def filter_theft_cases(data):
    # 假設標題列：編號, 案類, 發生日期, 發生時段, 發生地點
    result = []
    for row in data[1:]:  # 跳過標題
        case_type = row[1]
        if "盜" in case_type:
            result.append(row)
    return result

# 3. 計算各時段案量
def count_by_period(data):
    counts = {}
    for row in data:
        period = row[3]  # 發生時段 (如 "00~02")
        if period not in counts:
            counts[period] = 0
        counts[period] += 1
    return counts

# 4. ASCII 長條圖
def print_ascii_chart(count_dict):
    # 依時段排序（保持時間順序）
    sorted_periods = sorted(count_dict.keys())

    # 找出最大值作為縮放基準
    max_count = max(count_dict.values())

    # 設定長條圖最大寬度
    max_bar_width = 30

    print("\n=== 盜竊案件時段趨勢（ASCII 圖） ===\n")

    for period in sorted_periods:
        count = count_dict[period]

        # 算出應該畫幾個 #
        bar_len = int((count / max_count) * max_bar_width)
        bar = "#" * bar_len

        # 印出
        print(f"({period})  {bar:<30} ({count})")

    print("\n")

# ==========================================================
# 主程式示範（你只需要修改檔名）
# ==========================================================

if __name__ == "__main__":
    data = read_csv_file("/Users/hidakaiori/Desktop/20251125_homework/臺北市自行車竊盜點位資訊-UTF8-BOM (1).csv")
    theft_data = filter_theft_cases(data)
    period_counts = count_by_period(theft_data)
    print_ascii_chart(period_counts)
