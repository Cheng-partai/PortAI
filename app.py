import pandas as pd
df = pd.read_csv("dataset.csv")
print(df.head())
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dataset.csv")
# 假设数据里有时间列，把它转成日期格式
# 如果没有时间列，就选任意一列数值型数据画图
# 这里先用最简单的方式：取前20行画折线图
df_sample = df.head(20)
plt.plot(df_sample.index, df_sample.iloc[:, 0])  # 画第一列数据
plt.title("Port Traffic Trend (Sample)")
plt.xlabel("Record Index")
plt.ylabel("Value")
plt.savefig("first_chart.png")
print("Chart saved as first_chart.png")
import pandas as pd
import streamlit as st

# 模拟AIS船舶数据，不用读取csv
data = pd.DataFrame({
    "ship_id": [1,2,3,4,5],
    "lon": [121.5,121.6,121.7,121.4,121.8],
    "lat": [31.2,31.3,31.1,31.5,31.4],
    "speed": [8,6,12,5,9]
})
st.dataframe(data)