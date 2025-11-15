#!/usr/bin/env python3
"""
Interactive Vietnamese Stock Market Agent
Script đơn giản để test hệ thống
"""

import requests
import json

def main():
    base_url = "http://localhost:8000"
    
    print("🚀 Vietnamese Stock Market Agent - Interactive Mode")
    print("=" * 60)
    print("Các chức năng có sẵn:")
    print("1. Chat với AI về chứng khoán")
    print("2. Xem thông tin công ty")
    print("3. Xem dữ liệu giá lịch sử")
    print("4. Phân tích kỹ thuật")
    print("5. Thoát")
    print("=" * 60)
    
    while True:
        try:
            choice = input("\nChọn chức năng (1-5): ").strip()
            
            if choice == '5':
                print("👋 Tạm biệt!")
                break
                
            elif choice == '1':
                # Chat với AI
                question = input("\n🤔 Nhập câu hỏi của bạn: ").strip()
                if not question:
                    continue
                    
                print("⏳ Đang xử lý câu hỏi...")
                try:
                    response = requests.post(
                        f"{base_url}/api/agent",
                        json={"query": question},
                        timeout=30
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        print(f"\n🤖 AI trả lời:")
                        print(f"{result['answer']}")
                        if result.get('ticker_detected'):
                            print(f"📈 Mã phát hiện: {result['ticker_detected']}")
                    else:
                        print(f"❌ Lỗi: {response.status_code}")
                        
                except Exception as e:
                    print(f"❌ Lỗi kết nối: {e}")
            
            elif choice == '2':
                # Thông tin công ty
                ticker = input("\n🏢 Nhập mã chứng khoán (VIC, VNM, FPT...): ").strip().upper()
                if not ticker:
                    continue
                    
                try:
                    response = requests.get(f"{base_url}/api/company/{ticker}")
                    
                    if response.status_code == 200:
                        data = response.json()
                        print(f"\n📋 Thông tin {ticker}:")
                        print(f"Tên công ty: {data.get('company_name', 'N/A')}")
                        print(f"Ngành: {data.get('industry', 'N/A')}")
                        print(f"Vốn hóa: {data.get('market_cap', 'N/A'):,} VND")
                        print(f"Website: {data.get('website', 'N/A')}")
                        print(f"Trạng thái: {data.get('status', 'N/A')}")
                    else:
                        print(f"❌ Không tìm thấy thông tin cho {ticker}")
                        
                except Exception as e:
                    print(f"❌ Lỗi kết nối: {e}")
            
            elif choice == '3':
                # Dữ liệu giá
                ticker = input("\n📈 Nhập mã chứng khoán: ").strip().upper()
                if not ticker:
                    continue
                    
                period = input("Khoảng thời gian (3M/6M/1Y): ").strip() or "3M"
                
                try:
                    response = requests.get(
                        f"{base_url}/api/stock/{ticker}/history",
                        params={"period": period}
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        print(f"\n📊 Dữ liệu giá {ticker} - {period}:")
                        print(f"Số ngày: {data.get('data_points', 0)}")
                        print(f"Giá cao nhất: {data.get('summary', {}).get('highest_price', 0):,.0f} VND")
                        print(f"Giá thấp nhất: {data.get('summary', {}).get('lowest_price', 0):,.0f} VND")
                        print(f"Giá đóng cửa mới nhất: {data.get('summary', {}).get('latest_close', 0):,.0f} VND")
                        print(f"KL TB: {data.get('summary', {}).get('avg_volume', 0):,.0f} cổ phiếu")
                        
                        # Hiển thị 5 ngày gần nhất
                        if 'price_data' in data and len(data['price_data']) > 0:
                            print("\n5 ngày gần nhất:")
                            for day in data['price_data'][-5:]:
                                print(f"{day['date']}: {day['close']:,.0f} VND")
                    else:
                        print(f"❌ Không tìm thấy dữ liệu cho {ticker}")
                        
                except Exception as e:
                    print(f"❌ Lỗi kết nối: {e}")
            
            elif choice == '4':
                # Phân tích kỹ thuật
                ticker = input("\n🔍 Nhập mã chứng khoán: ").strip().upper()
                if not ticker:
                    continue
                    
                try:
                    response = requests.get(f"{base_url}/api/stock/{ticker}/technical")
                    
                    if response.status_code == 200:
                        data = response.json()
                        print(f"\n📈 Phân tích kỹ thuật {ticker}:")
                        
                        indicators = data.get('indicators', {})
                        for name, indicator in indicators.items():
                            if "error" not in indicator and "value" in indicator:
                                print(f"\n{name}:")
                                print(f"  Giá trị: {indicator['value']}")
                                if 'signal' in indicator:
                                    print(f"  Tín hiệu: {indicator['signal']}")
                                if 'interpretation' in indicator:
                                    print(f"  Diễn giải: {indicator['interpretation']}")
                        
                        if 'overall_analysis' in data:
                            print(f"\nTổng hợp: {data['overall_analysis']}")
                    else:
                        print(f"❌ Không thể phân tích {ticker}")
                        
                except Exception as e:
                    print(f"❌ Lỗi kết nối: {e}")
            
            else:
                print("⚠️ Vui lòng chọn 1-5")
                
        except KeyboardInterrupt:
            print("\n👋 Tạm biệt!")
            break
        except Exception as e:
            print(f"❌ Lỗi: {e}")

if __name__ == "__main__":
    main()