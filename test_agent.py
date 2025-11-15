import requests
import json
from datetime import datetime

class AgentTester:
    """Test script cho Vietnamese Stock Market Agent"""
    
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def test_agent_query(self, query: str):
        """Test gửi câu hỏi cho agent"""
        print(f"\n{'='*60}")
        print(f"Câu hỏi: {query}")
        print(f"{'='*60}")
        
        try:
            response = self.session.post(
                f"{self.base_url}/api/agent",
                json={"query": query},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"Câu trả lời: {result['answer']}")
                if result.get('ticker_detected'):
                    print(f"Mã chứng khoán phát hiện: {result['ticker_detected']}")
                print(f"Thời gian: {result['timestamp']}")
            else:
                print(f"Lỗi: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"Lỗi khi gọi API: {str(e)}")
    
    def test_company_info(self, ticker: str):
        """Test lấy thông tin công ty"""
        print(f"\n{'='*60}")
        print(f"Thông tin công ty: {ticker}")
        print(f"{'='*60}")
        
        try:
            response = self.session.get(f"{self.base_url}/api/company/{ticker}")
            
            if response.status_code == 200:
                result = response.json()
                print(f"Tên công ty: {result.get('company_name', 'N/A')}")
                print(f"Ngành nghề: {result.get('industry', 'N/A')}")
                print(f"Vốn hóa: {result.get('market_cap', 'N/A')}")
                print(f"Website: {result.get('website', 'N/A')}")
            else:
                print(f"Lỗi: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"Lỗi khi gọi API: {str(e)}")
    
    def test_stock_history(self, ticker: str, period: str = "3M"):
        """Test lấy dữ liệu giá lịch sử"""
        print(f"\n{'='*60}")
        print(f"Dữ liệu giá {ticker} - {period}")
        print(f"{'='*60}")
        
        try:
            response = self.session.get(
                f"{self.base_url}/api/stock/{ticker}/history",
                params={"period": period}
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"Số điểm dữ liệu: {result.get('data_points', 0)}")
                print(f"Khoảng thời gian: {result.get('period', 'N/A')}")
                print(f"Giá cao nhất: {result.get('summary', {}).get('highest_price', 'N/A')}")
                print(f"Giá thấp nhất: {result.get('summary', {}).get('lowest_price', 'N/A')}")
                print(f"Giá đóng cửa mới nhất: {result.get('summary', {}).get('latest_close', 'N/A')}")
                
                if 'price_data' in result and len(result['price_data']) > 0:
                    print(f"Dữ liệu mẫu (5 ngày đầu):")
                    for i, day_data in enumerate(result['price_data'][:5]):
                        print(f"  {day_data['date']}: Open={day_data['open']}, Close={day_data['close']}, Volume={day_data['volume']}")
            else:
                print(f"Lỗi: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"Lỗi khi gọi API: {str(e)}")
    
    def test_technical_analysis(self, ticker: str):
        """Test phân tích kỹ thuật"""
        print(f"\n{'='*60}")
        print(f"Phân tích kỹ thuật: {ticker}")
        print(f"{'='*60}")
        
        try:
            response = self.session.get(f"{self.base_url}/api/stock/{ticker}/technical")
            
            if response.status_code == 200:
                result = response.json()
                
                print("Chỉ số kỹ thuật:")
                indicators = result.get('indicators', {})
                
                for indicator_name, indicator_data in indicators.items():
                    if "error" not in indicator_data:
                        print(f"\n{indicator_name}:")
                        if "value" in indicator_data:
                            print(f"  Giá trị: {indicator_data['value']}")
                        if "signal" in indicator_data:
                            print(f"  Tín hiệu: {indicator_data['signal']}")
                        if "interpretation" in indicator_data:
                            print(f"  Diễn giải: {indicator_data['interpretation']}")
                        if "trend_analysis" in indicator_data:
                            print(f"  Phân tích xu hướng: {indicator_data['trend_analysis']}")
                
                if 'overall_analysis' in result:
                    print(f"\nTổng hợp: {result['overall_analysis']}")
                    
            else:
                print(f"Lỗi: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"Lỗi khi gọi API: {str(e)}")

def main():
    """Chạy các test mẫu"""
    
    # Kiểm tra server có đang chạy không
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code != 200:
            print("Server không phản hồi. Hãy chắc chắn rằng server đang chạy.")
            return
    except:
        print("Không thể kết nối đến server. Hãy chạy 'python main.py' trước.")
        return
    
    tester = AgentTester()
    
    print("Bắt đầu test Vietnamese Stock Market Agent")
    print(f"Thời gian: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Test các câu hỏi mẫu
    sample_queries = [
        "Cho tôi biết thông tin về công ty VIC",
        "Giá cổ phiếu VNM gần đây như thế nào?",
        "Phân tích kỹ thuật cho FPT với SMA20 và RSI14",
        "Dữ liệu giá VCB trong 3 tháng gần nhất",
        "Chỉ số RSI của HPG là bao nhiêu?",
        "So sánh giá hiện tại với SMA50 của MSN",
        "Tình hình giao dịch CTG thời gian gần đây",
        "Có nên mua cổ phiếu VRE không? Phân tích kỹ thuật giúp tôi"
    ]
    
    # Chạy test với một số câu hỏi mẫu
    for query in sample_queries[:4]:  # Chạy 4 câu đầu tiên
        tester.test_agent_query(query)
    
    # Test API trực tiếp
    print("\n" + "="*60)
    print("TEST API TRỰC TIẾP")
    print("="*60)
    
    # Test thông tin công ty
    tester.test_company_info("VIC")
    
    # Test dữ liệu giá
    tester.test_stock_history("VNM", "3M")
    
    # Test phân tích kỹ thuật
    tester.test_technical_analysis("FPT")
    
    print("\n" + "="*60)
    print("Hoàn thành test!")
    print("="*60)

if __name__ == "__main__":
    main()