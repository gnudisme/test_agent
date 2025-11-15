# 🚀 QUICK START - Vietnamese Stock Market Agent

## Cách 1: Interactive Mode (Đơn giản nhất)
```bash
python interactive.py
```
Chọn chức năng từ menu, nhập mã chứng khoán và xem kết quả ngay!

## Cách 2: Demo Script (Tương tác với AI)
```bash
python demo.py
```
Gõ câu hỏi tiếng Việt tự nhiên như:
- "Cho tôi biết thông tin về công ty VIC"
- "Phân tích kỹ thuật cho cổ phiếu FPT"
- "Giá VNM gần đây thế nào?"

## Cách 3: API Direct (Cho developers)

### 🔍 Test nhanh với curl:
```bash
# Server info
curl http://localhost:8000/

# Company info
curl http://localhost:8000/api/company/VIC

# Stock history
curl "http://localhost:8000/api/stock/VNM/history?period=3M"

# Technical analysis
curl http://localhost:8000/api/stock/FPT/technical

# Chat with AI
curl -X POST "http://localhost:8000/api/agent" \
  -H "Content-Type: application/json" \
  -d '{"query": "Phân tích kỹ thuật cho VIC"}'
```

### 🐍 Test với Python:
```python
import requests

# 1. Lấy thông tin công ty
print("=== THÔNG TIN CÔNG TY ===")
company = requests.get("http://localhost:8000/api/company/VIC").json()
print(f"Mã: {company['ticker']}")
print(f"Tên: {company['company_name']}")
print(f"Ngành: {company['industry']}")

# 2. Lấy dữ liệu giá
print("\n=== DỮ LIỆU GIÁ ===")
price = requests.get("http://localhost:8000/api/stock/VNM/history?period=3M").json()
print(f"Giá mới nhất: {price['summary']['latest_close']:,} VND")
print(f"Giá cao nhất: {price['summary']['highest_price']:,} VND")
print(f"Số ngày: {price['data_points']}")

# 3. Phân tích kỹ thuật
print("\n=== PHÂN TÍCH KỸ THUẬT ===")
tech = requests.get("http://localhost:8000/api/stock/FPT/technical").json()
for name, data in tech['indicators'].items():
    if 'value' in data:
        print(f"{name}: {data['value']} ({data.get('signal', 'N/A')})")

# 4. Chat với AI (nếu có quota)
print("\n=== CHAT VỚI AI ===")
try:
    ai = requests.post("http://localhost:8000/api/agent", 
                      json={"query": "SMA20 của VIC là bao nhiêu?"}).json()
    print(f"AI: {ai['answer']}")
except:
    print("AI: Không có quota (dùng API key khác)")
```

## 📋 CÁC MÃ CHỨNG KHOÁN PHỔ BIẾN
- **VIC**: Tập đoàn Vingroup
- **VNM**: Vinamilk  
- **FPT**: FPT Corporation
- **VCB**: Vietcombank
- **CTG**: VietinBank
- **BID**: BIDV
- **HPG**: Hòa Phát Group
- **MSN**: Masan Group
- **SAB**: Sabeco
- **BVH**: Bảo Việt Holdings

## 🎯 VÍ DỤ CÂU HỎI CHO AI
```text
1. "Cho tôi biết thông tin về công ty VIC"
2. "Phân tích kỹ thuật cho cổ phiếu FPT"
3. "Giá VNM gần đây thế nào?"
4. "Chỉ số RSI của HPG là bao nhiêu?"
5. "Có nên mua VCB lúc này không?"
6. "So sánh giá hiện tại với SMA50 của MSN"
7. "Xu hướng giá của VNM trong ngắn hạn?"
8. "Dữ liệu giao dịch CTG 3 tháng gần nhất"
```

## ⚠️ LƯU Ý
- **Server phải đang chạy**: `python main.py`
- **Port 8000**: Phải trống để server hoạt động
- **OpenAI API Key**: Cần có quota để AI hoạt động
- **Mock Data**: Khi VnStock API lỗi, dùng data mẫu để test

## 🔧 KHẮC PHỤC LỖI
1. **Server không chạy**: Kiểm tra port 8000, chạy lại `python main.py`
2. **AI không trả lời**: Kiểm tra OpenAI quota, thay API key
3. **Không có dữ liệu**: Dùng mã chứng khoán phổ biến (VIC, VNM, FPT...)

---
**🎉 Bắt đầu khám phá thị trường chứng khoán Việt Nam với AI!**