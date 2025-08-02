#--------------------------
# Tạo dữ liệu giá cổ phiếu giả lập theo thời gian
#--------------------------
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_stock_data(stock_name="ABC", days=100):
    # Tạo mốc thời gian lùi về 100 ngày trước
    dates = [datetime.now() - timedelta(days=i) for i in range(days)][::-1]
    
    # Sinh dữ liệu giá (giá ngẫu nhiên nhưng tăng trưởng nhẹ)
    prices = np.cumsum(np.random.normal(loc=0.5, scale=2, size=days)) + 100
    
    df = pd.DataFrame({
        'Date': dates,
        'Stock': stock_name,
        'Price': prices
    })
    return df
