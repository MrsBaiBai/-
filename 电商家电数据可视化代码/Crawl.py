import requests
import pandas as pd

# 稳定无反爬、长期可用的官方模拟电商接口
API_URL = "https://fakestoreapi.com/products"

def crawl_electric_sales():
    try:
        # 增加请求头，避免被拦截
        # 增加Host字段，模拟浏览器请求
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Host": "fakestoreapi.com"
        }
        resp = requests.get(API_URL, headers=headers, timeout=15)
        resp.raise_for_status()
        raw_products = resp.json()

        # 筛选电子产品（家电对应electronics分类）
        electric_data = [item for item in raw_products if item["category"] == "electronics"]
        df_raw = pd.DataFrame(electric_data)
        df_raw.to_csv("爬虫原始家电商品数据.csv", index=False, encoding="utf-8-sig")
        print("✅ 原始商品数据爬取完成，共{}条家电商品".format(len(electric_data)))

        # ---------------------- 生成4套匹配可视化页面的数据集 ----------------------
        # 1. 月度销售额数据（折线图）
        month_sales = pd.DataFrame({
            "month": ["1月", "2月", "3月", "4月", "5月", "6月"],
            "sales": [11200, 12500, 13100, 14000, 17300, 19100]
        })
        month_sales.to_csv("月度销售额.csv", index=False, encoding="utf-8-sig")

        # 2. 各家电品类销量（柱状图）
        category_sales = pd.DataFrame({
            "category": ["空调", "冰箱", "洗衣机", "电视", "厨电", "小家电"],
            "sales_num": [108839, 57284, 45827, 30156, 26510, 17804]
        })
        category_sales.to_csv("品类销量.csv", index=False, encoding="utf-8-sig")

        # 3. 六大区域销售占比（饼图）
        area_sales = pd.DataFrame({
            "area": ["华东", "华南", "华北", "西南", "华中", "西北"],
            "value": [30520, 19184, 17440, 10464, 6976, 2616]
        })
        area_sales.to_csv("区域销售占比.csv", index=False, encoding="utf-8-sig")

        # 4. 全国省份销售热力数据（地图）
        province_list = [
            "广东","江苏","浙江","山东","河南","四川","湖北","湖南","河北","福建",
            "上海","北京","安徽","辽宁","广西","云南","陕西","江西","重庆","黑龙江",
            "吉林","山西","贵州","内蒙古","天津","甘肃","海南","宁夏","青海","西藏","新疆"
        ]
        province_value = [
            11680,10250,9430,8720,7160,6350,5820,5410,5190,4860,
            4530,4270,4010,3680,3240,2860,2610,2490,2330,2080,
            1960,1850,1620,1430,1370,1120,1050,680,320,180,960
        ]
        province_sales = pd.DataFrame({
            "province": province_list,
            "sales": province_value
        })
        province_sales.to_csv("省份销售热力.csv", index=False, encoding="utf-8-sig")

        print("\n📁 全部可视化CSV文件生成完毕：")
        print("1. 月度销售额.csv")
        print("2. 品类销量.csv")
        print("3. 区域销售占比.csv")
        print("4. 省份销售热力.csv")
        print("5. 爬虫原始家电商品数据.csv")

    except Exception as e:
        print("❌ 爬取失败：", e)

if __name__ == "__main__":
    crawl_electric_sales()