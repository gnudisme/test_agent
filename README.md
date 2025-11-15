# Vietnamese Stock Market Financial Agent

## 🎯 Giới thiệu

Agent thông minh hỗ trợ nhà đầu tư chứng khoán Việt Nam với khả năng:

- 🔍 **Tra cứu thông tin doanh nghiệp** theo mã chứng khoán
- 📈 **Lấy dữ liệu giá lịch sử** với các bộ lọc thời gian
- 📊 **Tính toán chỉ số phân tích kỹ thuật** (SMA, RSI)
- 💬 **Trả lời câu hỏi bằng tiếng Việt** tự nhiên qua API

## 🚀 Cài đặt nhanh

### 1. Clone và cài đặt
```bash
git clone <repository-url>
cd vietnamese-stock-agent
chmod +x setup.sh
./setup.sh
```

### 2. Cấu hình API key
```bash
cp .env.example .env
# Chỉnh sửa .env và thêm OPENAI_API_KEY của bạn
```

### 3. Chạy ứng dụng
```bash
# Kích hoạt virtual environment
source venv/bin/activate  # Linux/Mac
# hoặc
venv\Scripts\activate  # Windows

# Chạy demo tương tác
python demo.py

# Hoặc chạy server API
python main.py
```

## 📋 Cách sử dụng

### 1. Demo tương tác
```bash
python demo.py
```

Giao diện sẽ hiển thị và bạn có thể đặt câu hỏi như:
- "Cho tôi biết thông tin về công ty VIC"
- "Phân tích kỹ thuật cho cổ phiếu FPT"
- "Giá VNM gần đây thế nào?"
- "Chỉ số RSI của HPG là bao nhiêu?"

### 2. API Endpoints

Khi server đang chạy (`python main.py`), bạn có thể gọi API:

#### Chat với Agent
```bash
curl -X POST "http://localhost:8000/api/agent" \
  -H "Content-Type: application/json" \
  -d '{"query": "Phân tích kỹ thuật cho VIC"}'
```

#### Lấy thông tin công ty
```bash
curl "http://localhost:8000/api/company/VIC"
```

#### Lấy dữ liệu giá lịch sử
```bash
curl "http://localhost:8000/api/stock/VNM/history?period=3M"
```

#### Phân tích kỹ thuật
```bash
curl "http://localhost:8000/api/stock/FPT/technical?period=6M"
```

## 🛠️ Kiến trúc

### Cấu trúc dự án
```
vietnamese-stock-agent/
├── main.py                 # FastAPI server
├── demo.py                 # Demo tương tác
├── test_agent.py          # Test script
├── vietnamese_stock_agent.py  # Agent chính
├── vnstock_client.py      # VnStock API client
├── technical_analysis.py  # Tính toán chỉ số kỹ thuật
├── requirements.txt       # Dependencies
├── .env.example          # Mẫu file cấu hình
└── README.md             # Tài liệu này
```

### Các thành phần chính

1. **VietnameseStockAgent**: Agent chính sử dụng LangChain và OpenAI
2. **VnStockAPI**: Client để lấy dữ liệu từ VnStock
3. **TechnicalAnalysis**: Module tính toán SMA, RSI và các chỉ số khác
4. **FastAPI Server**: REST API endpoints

## 📊 Các chỉ số kỹ thuật hỗ trợ

### Simple Moving Average (SMA)
- Tính trung bình động đơn giản
- Hỗ trợ nhiều khung thời gian (SMA10, SMA20, SMA50, ...)
- Phân tích xu hướng so với giá hiện tại

### Relative Strength Index (RSI)
- Tính chỉ số sức mạnh tương đối
- Mặc định RSI14 (14 ngày)
- Phân tích tín hiệu quá mua/quá bán
- Diễn giải ý nghĩa chỉ số

## 🔧 Cấu hình

### Environment Variables
```env
OPENAI_API_KEY=your_openai_api_key_here
VNSTOCK_API_URL=https://api.vnstock.com
DEBUG=False
HOST=0.0.0.0
PORT=8000
```

### Tùy chỉnh
- Chỉnh sửa `technical_analysis.py` để thêm chỉ số mới
- Sửa `vietnamese_stock_agent.py` để thay đổi behavior của agent
- Cập nhật `vnstock_client.py` để hỗ trợ thêm API endpoints

## 🧪 Testing

### Test tự động
```bash
python test_agent.py
```

### Test thủ công
Sử dụng các endpoint API hoặc chạy demo để test các tính năng:

1. **Test tra cứu thông tin**: "Cho tôi biết về VIC"
2. **Test dữ liệu giá**: "Giá VNM 6 tháng gần đây"
3. **Test phân tích kỹ thuật**: "RSI và SMA20 của FPT"
4. **Test tư vấn**: "Có nên mua VCB không?"

## 📝 Lưu ý

1. **API Key**: Cần có OpenAI API key để agent hoạt động
2. **VnStock API**: Sử dụng API miễn phí của VnStock, có thể có giới hạn
3. **Dữ liệu**: Dữ liệu có thể bị delay, không nên dùng cho giao dịch thực tế
4. **Ngôn ngữ**: Agent được tối ưu cho tiếng Việt

## 🤝 Đóng góp

1. Fork repository
2. Tạo branch cho tính năng mới
3. Commit thay đổi
4. Push lên branch
5. Tạo Pull Request

## 📄 License

MIT License - xem file LICENSE để biết chi tiết.

## ⚠️ Disclaimer

- Agent này chỉ phục vụ mục đích thông tin và giáo dục
- Không nên sử dụng cho quyết định đầu tư thực tế
- Luôn kiểm tra thông tin từ nhiều nguồn trước khi đầu tư
- Thị trường chứng khoán có rủi ro, hãy cân nhắc kỹ lưỡng

---

**Happy investing! 📈🇻🇳**