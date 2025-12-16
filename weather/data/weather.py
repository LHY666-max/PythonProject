import requests
from bs4 import BeautifulSoup
import csv
import time


class Weather:
    def __init__(self, cityName, realName):
        self.headers = {
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36 Edg/142.0.0.0'
        }
        self.cityName = cityName
        self.realName = realName

        # 为每个城市创建单独的文件
        self.filename = f'weather_data_{self.cityName}.csv'
        # 初始化时先写入表头
        with open(self.filename, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=[
                'Date',
                'Condition',
                'TempHighLow',
                'WindPowerDirection'
            ])
            writer.writeheader()

    def send_request(self, year, month):
        # 修正URL格式 - 使用f-string
        month_str = str(month).zfill(2)  # 确保月份是两位数
        url = f'https://www.tianqihoubao.com/lishi/{self.cityName}/month/{year}{month_str}.html'
        print(f"正在请求: {url}")
        try:
            resp = requests.get(url, headers=self.headers, timeout=10)
            print(f"状态码: {resp.status_code}")
            if resp.status_code == 200:
                return self.parse_resp(resp.text, year, month)
            else:
                print(f"请求失败，状态码: {resp.status_code}")
                return False
        except Exception as e:
            print(f"请求出错: {e}")
            return False

    def parse_resp(self, resp, year, month):
        """
        解析数据
        """
        soup = BeautifulSoup(resp, 'html.parser')
        tr_list = soup.find_all('tr')

        print(f"找到 {len(tr_list)} 行数据")

        data_count = 0
        data_list = []

        for i, d in enumerate(tr_list[1:]):
            td_list = d.find_all('td')

            if len(td_list) < 4:
                print(f"警告: 第{i + 2}行只有{len(td_list)}个单元格，跳过该行")
                continue

            try:
                Date = td_list[0].get_text().strip()
                Condition = td_list[1].get_text().strip()
                TempHighLow = td_list[2].get_text().strip()
                WindPowerDirection = td_list[3].get_text().strip()

                if not any(char.isdigit() for char in Date):
                    continue

                print(f"{Date} | {Condition} | {TempHighLow} | {WindPowerDirection}")

                data_dict = {
                    'Date': Date,
                    'Condition': Condition,
                    'TempHighLow': TempHighLow,
                    'WindPowerDirection': WindPowerDirection
                }
                data_list.append(data_dict)
                data_count += 1
            except Exception as e:
                print(f"处理第{i + 2}行时出错: {e}")

        if data_list:
            self.save_data(data_list)

        print(f"\n{year}年{month}月成功提取 {data_count} 条天气数据")
        return True

    def save_data(self, data_list):
        """
        存储数据
        """
        with open(self.filename, 'a', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=[
                'Date',
                'Condition',
                'TempHighLow',
                'WindPowerDirection'
            ])
            for data_dict in data_list:
                writer.writerow(data_dict)

    def run(self, start_year=2023, end_year=2024):
        """
        运行爬虫
        """
        for year in range(start_year, end_year):
            for month in range(1, 13):
                success = self.send_request(year, month)
                if not success:
                    print(f"获取{year}年{month}月数据失败")
                time.sleep(1)


if __name__ == '__main__':
    cityDict = {'xian': '西安', 'shanghai': '上海', 'beijing': '北京'}

    for city_code, city_name in cityDict.items():
        print(f"\n开始爬取{city_name}的天气数据...")
        weather = Weather(city_code, city_name)
        weather.run(start_year=2023, end_year=2024)
        print(f"{city_name}的天气数据爬取完成，保存在 weather_data_{city_code}.csv")