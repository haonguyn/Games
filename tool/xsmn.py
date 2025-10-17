import requests
from bs4 import BeautifulSoup
from collections import Counter
from datetime import datetime, timedelta
import pandas as pd
import os

# ✅ Danh sách ngày trong 30 ngày gần nhất (bỏ ngày hôm nay vì có thể chưa có kết quả)
# Lấy danh sách ngày cách nhau mỗi 7 ngày, trong vòng 30 ngày gần nhất
def get_last_30_dates():
    today = datetime.now()
    return [(today - timedelta(days=i)).strftime('%d-%m-%Y') for i in range(0, 36, 7)]
def parse_lottery_mien_nam(soup):
    all_data = {}
    tables = soup.select("table.bkqmiennam")

    for table in tables:
        province_tag = table.select_one("td.tentinh")
        if not province_tag:
            continue

        province = province_tag.get_text(strip=True)
        print(f"🔍 Đang xử lý đài: {province}")

        prize_classes = ['giaidb', 'giai1', 'giai2', 'giai3', 'giai4', 'giai5', 'giai6', 'giai7', 'giai8']
        giai_theo_loai = {prize: [] for prize in prize_classes}
        all_numbers = []

        for prize in prize_classes:
            td_tags = table.select(f"td.{prize}")
            for td in td_tags:
                divs = td.find_all("div")
                for div in divs:
                    num = div.get_text(strip=True)
                    if num.isdigit() and len(num) >= 2:
                        ba_cang = num[-2:]  # lấy 2 số cuối
                        all_numbers.append(ba_cang)
                        giai_theo_loai[prize].append(ba_cang)

        all_data[province] = {
            "all_numbers": all_numbers,
            "giai_theo_loai": giai_theo_loai
        }

    return all_data
def get_lottery_data(date_str):
    url = f"https://www.minhngoc.net.vn/ket-qua-xo-so/mien-nam/{date_str}.html"
    headers = {
        # ... như cũ
    }

    try:
        print(f"⏳ Đang lấy dữ liệu ngày: {date_str} - URL: {url}")
        res = requests.get(url, headers=headers, timeout=10)
        res.raise_for_status()

        os.makedirs("debug_html", exist_ok=True)
        with open(f"debug_html/{date_str}.html", "w", encoding="utf-8") as f:
            f.write(res.text)

        soup = BeautifulSoup(res.text, "html.parser")
        all_data = parse_lottery_mien_nam(soup)
        return all_data

    except Exception as e:
        print(f"❌ Lỗi khi lấy dữ liệu ngày {date_str}: {e}")
        return {}
def collect_all_data():
    all_data = []
    all_by_prize = {prize: [] for prize in ['giaidb', 'giai1', 'giai2', 'giai3', 'giai4', 'giai5', 'giai6', 'giai7', 'giai8']}

    for date in get_last_30_dates():
        day_data = get_lottery_data(date)
        if day_data:
            for province, data in day_data.items():
                print(f"📍 Gom dữ liệu từ đài: {province}")
                all_data.extend(data["all_numbers"])
                for prize, nums in data["giai_theo_loai"].items():
                    all_by_prize[prize].extend(nums)
        else:
            print(f"⚠️ Không có dữ liệu cho ngày {date}")

    return all_data, all_by_prize
def analyze_frequency(numbers):
    counter = Counter(numbers)
    df = pd.DataFrame(counter.items(), columns=['Number', 'Count'])
    df['Probability'] = df['Count'] / len(numbers)
    df = df.sort_values(by='Count', ascending=False).reset_index(drop=True)
    return df

# ✅ Dự đoán top N số
def predict_top_numbers(df, top_n=5):
    return df.head(top_n)

# ✅ Chạy chương trình
def main():
    all_numbers, giai_theo_loai = collect_all_data()
    if all_numbers:
        result_df = analyze_frequency(all_numbers)
        top_predictions = predict_top_numbers(result_df)

        print("\n🎯 Top 5 số ba càng có khả năng về cao nhất hôm nay:")
        print(top_predictions)

        result_df.to_csv("thong_ke_ba_cang.csv", index=False)
        print("📁 Đã lưu thống kê vào file: thong_ke_ba_cang.csv")

        # ✅ Xuất thống kê theo từng giải
        for prize, nums in giai_theo_loai.items():
            if nums:
                df = analyze_frequency(nums)
                df.to_csv(f"thong_ke_{prize}.csv", index=False)
                print(f"📁 Đã lưu thống kê giải {prize} vào file: thong_ke_{prize}.csv")
    else:
        print("⚠️ Không lấy được dữ liệu để phân tích.")

if __name__ == "__main__":
    main()
