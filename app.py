#--------------------------
# Giao diện Streamlit hiển thị biểu đồ giá cổ phiếu giả lập
#--------------------------
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from data_generator import generate_stock_data

st.set_page_config(page_title="Demo Chứng khoán", layout="wide")

# Tiêu đề
st.title("📈 Ứng dụng Demo Chứng khoán - Dữ liệu Giả lập")

# Lựa chọn mã cổ phiếu
stock_list = ["ABC", "XYZ", "DEF"]
selected_stock = st.selectbox("Chọn mã cổ phiếu", stock_list)

# Sinh dữ liệu
df = generate_stock_data(stock_name=selected_stock)

# Hiển thị bảng
st.subheader("Bảng dữ liệu giá")
st.dataframe(df.tail(10))

# Vẽ biểu đồ
st.subheader("Biểu đồ giá cổ phiếu")
fig, ax = plt.subplots()
ax.plot(df["Date"], df["Price"], label=selected_stock)
ax.set_xlabel("Ngày")
ax.set_ylabel("Giá")
ax.legend()
st.pyplot(fig)

# Watermark bản quyền
st.markdown("""
---
📌 **Author: Dam Van Vi**  
📞 **Contact: +84.966752161**
""")
