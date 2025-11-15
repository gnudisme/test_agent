# 📚 HƯỚNG DẪN SỬ DỤNG VIETNAMESE STOCK MARKET AGENT

## 🚀 Cách sử dụng hệ thống

### 1️⃣ **Khởi động Server**
```bash
# Chạy server FastAPI
python main.py
```

Server sẽ chạy tại: **http://localhost:8000**

### 2️⃣ **Cách sử dụng Demo Script (Tương tác trực tiếp)**
```bash
# Chạy demo script tương tác
python demo.py
```

### 3️⃣ **Cách sử dụng API Endpoints**

#### 📋 **A. Agent API - Chat với AI bằng tiếng Việt**
```bash
# Gửi câu hỏi tiếng Việt
curl -X POST "http://localhost:8000/api/agent" \
  -H "Content-Type: application/json" \
  -d '{"query": "Cho tôi biết thông tin về công ty VIC"}'

# Các câu hỏi mẫu:
# - "Phân tích kỹ thuật cho cổ phiếu FPT"
# - "Giá VNM gần đây thế nào?"
# - "Chỉ số RSI của HPG là bao nhiêu?"
# - "Có nên mua VCB lúc này không?"
```

#### 🏢 **B. Company Info API - Thông tin doanh nghiệp**
```bash
# Lấy thông tin công ty theo mã chứng khoán
curl "http://localhost:8000/api/company/VIC"

# Các mã phổ biến: VIC, VNM, FPT, VCB, CTG, BID, HPG, MSN
```

#### 📈 **C. Stock History API - Dữ liệu giá lịch sử**
```bash
# Lấy dữ liệu giá 3 tháng gần nhất
curl "http://localhost:8000/api/stock/VNM/history?period=3M"

# Lấy dữ liệu theo khoảng thời gian khác
curl "http://localhost:8000/api/stock/VNM/history?period=6M"
curl "http://localhost:8000/api/stock/VNM/history?period=1Y"

# Lấy dữ liệu theo ngày cụ thể
curl "http://localhost:8000/api/stock/VNM/history?start_date=2024-01-01&end_date=2024-12-31"
```

#### 📊 **D. Technical Analysis API - Phân tích kỹ thuật**
```bash
# Phân tích kỹ thuật cơ bản (SMA10,20,50 và RSI14)
curl "http://localhost:8000/api/stock/FPT/technical"

# Tùy chỉnh chỉ số SMA
curl "http://localhost:8000/api/stock/FPT/technical?sma_windows=5,10,20"

# Tùy chỉnh RSI window
curl "http://localhost:8000/api/stock/FPT/technical?rsi_window=21"

# Kết hợp nhiều tham số
curl "http://localhost:8000/api/stock/FPT/technical?period=3M&sma_windows=10,30&rsi_window=14"
```

## 📝 **Ví dụ sử dụng Python**

```python
import requests

# Gửi câu hỏi tiếng Việt
response = requests.post(
    "http://localhost:8000/api/agent",
    json={"query": "Phân tích kỹ thuật cho cổ phiếu VIC"}
)
result = response.json()
print(f"Câu trả lời: {result['answer']}")

# Lấy dữ liệu giá
data = requests.get("http://localhost:8000/api/stock/VNM/history?period=3M").json()
print(f"Giá đóng cửa mới nhất: {data['summary']['latest_close']}")

# Phân tích kỹ thuật
tech = requests.get("http://localhost:8000/api/stock/FPT/technical").json()
print(f"SMA20: {tech['indicators']['SMA20']['value']}")
print(f"RSI14: {tech['indicators']['RSI14']['value']}")
```

## 🎯 **Các loại câu hỏi có thể hỏi Agent**

### 📈 **Về giá cổ phiếu**
- "Giá VIC hiện tại bao nhiêu?"
- "VNM đã tăng bao nhiêu % trong tháng qua?"
- "So sánh giá FPT với VCB"

### 🏢 **Về thông tin công ty**
- "Cho tôi biết thông tin về công ty VIC"
- "Vinamilk làm ngành gì?"
- "Vốn hóa thị trường của FPT"

### 📊 **Về phân tích kỹ thuật**
- "Phân tích kỹ thuật cho cổ phiếu HPG"
- "Chỉ số RSI của MSN là bao nhiêu?"
- "SMA20 của VCB đang ở mức nào?"
- "Xu hướng giá của VNM là gì?"

### 💡 **Về tư vấn đầu tư**
- "Có nên mua VIC lúc này không?"
- "Phân tích kỹ thuật cho VNM có tín hiệu gì?"
- "Nên mua hay bán FPT?"

## ⚠️ **Lưu ý quan trọng**

1. **API Key**: Cần có OpenAI API key hợp lệ để agent hoạt động
2. **Quota**: Nếu gặp lỗi quota, cần nạp thêm credits hoặc nâng cấp plan
3. **Mock Data**: Khi VnStock API không hoạt động, hệ thống sẽ dùng mock data để demo
4. **Tiếng Việt**: Agent hiểu và trả lời bằng tiếng Việt tự nhiên

## 🔧 **Xử lý lỗi thường gặp**

### Lỗi OpenAI Quota
```json
{"error": "You exceeded your current quota"}
```
→ Kiểm tra billing account hoặc dùng API key khác

### Lỗi Server không phản hồi
→ Kiểm tra server đang chạy: `python main.py`
→ Kiểm tra port 8000 có bị chiếm không

### Lỗi Không tìm thấy dữ liệu
→ Dùng mã chứng khoán hợp lệ: VIC, VNM, FPT, VCB, CTG, BID, HPG, MSN
→ Thử lại sau vài giây (API VnStock đôi khi chậm)

---
**🎉 Hệ thống đã sẵn sàng! Bắt đầu khám phá thị trường chứng khoán Việt Nam với AI assistant thông minh!**