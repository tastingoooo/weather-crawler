

import requests
import json
import pandas as pd
import sqlite3
import os

def get_api_token():
    """獲取 API Token，優先使用 Streamlit secrets，否則使用環境變數或預設值"""
    try:
        import streamlit as st
        return st.secrets.get("CWA_API_TOKEN", "CWB-74ABA257-63B3-4FED-962F-08CE3ADF83D7")
    except:
        return os.environ.get("CWA_API_TOKEN", "CWB-74ABA257-63B3-4FED-962F-08CE3ADF83D7")

def fetch_cwa_agri_weather(db_path="data.db"):
    url = "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/F-A0010-001"
    params = {
        "Authorization": get_api_token(),
        "downloadType": "WEB",
        "format": "JSON"
    }


    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        # 將資料寫入檔案（可選）
        with open("F-A0010-001.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print("資料抓取成功！已存成 F-A0010-001.json")


        # Extract temperature info for each location and each day

        import datetime
        records = []
        try:
            agr_data = data['cwaopendata']['resources']['resource']['data']['agrWeatherForecasts']
            locs = agr_data['weatherForecasts']['location']
            # 取得起始日期
            start_date = None
            try:
                start_date = agr_data['weatherProfile']
                # 其實正確欄位是 validTime.startTime
                start_date = data['cwaopendata']['resources']['resource']['metadata']['temporal']['validTime']['startTime']
                # 格式：2025-12-04T00:00:00+08:00
                start_date = start_date.split('T')[0]
            except Exception:
                start_date = None
            for loc in locs:
                name = loc.get('locationName', '')
                weather_elements = loc.get('weatherElements', {})
                maxT_daily = weather_elements.get('MaxT', {}).get('daily', [])
                minT_daily = weather_elements.get('MinT', {}).get('daily', [])
                for i in range(min(len(maxT_daily), len(minT_daily))):
                    # 取得日期
                    date = maxT_daily[i].get('date') or minT_daily[i].get('date')
                    if not date and start_date:
                        # 若無date欄位，則用起始日加i天
                        try:
                            d = datetime.datetime.strptime(start_date, "%Y-%m-%d") + datetime.timedelta(days=i)
                            date = d.strftime("%Y-%m-%d")
                        except Exception:
                            date = None
                    max_temp = maxT_daily[i].get('temperature')
                    min_temp = minT_daily[i].get('temperature')
                    records.append({
                        'Location': name,
                        'Date': date,
                        'MaxTemperature': max_temp,
                        'MinTemperature': min_temp
                    })
        except Exception as e:
            print("解析溫度資料時發生錯誤:", e)
            return data

        # Create table

        df = pd.DataFrame(records)
        print(df)
        df.to_csv("temperature_table.csv", index=False, encoding="utf-8-sig")
        print("已存成 temperature_table.csv")

        # Save to SQLite database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        # Create table if not exists
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS temperature (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                location TEXT,
                date TEXT,
                max_temperature REAL,
                min_temperature REAL
            )
        ''')
        # 清空舊資料以確保資料是最新的
        cursor.execute('DELETE FROM temperature')
        # Insert data
        for rec in records:
            cursor.execute('''
                INSERT INTO temperature (location, date, max_temperature, min_temperature)
                VALUES (?, ?, ?, ?)
            ''', (rec['Location'], rec['Date'], rec['MaxTemperature'], rec['MinTemperature']))
        conn.commit()
        conn.close()
        print(f"已存成 SQLite 資料庫 {db_path}")

        return data

    except requests.exceptions.RequestException as e:
        print("資料抓取失敗:", e)
        return None


if __name__ == "__main__":
    fetch_cwa_agri_weather()
