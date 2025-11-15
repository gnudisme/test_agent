#!/usr/bin/env python3
"""
Test script cho các tính năng nâng cao của Vietnamese Stock Market Agent
"""

import requests
import json
from datetime import datetime
import time

# API base URL
BASE_URL = "http://localhost:8000"

def print_table(title, data, headers=None):
    """In bảng dữ liệu với định dạng đẹp"""
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}")
    
    if isinstance(data, list) and len(data) > 0:
        if headers is None:
            headers = list(data[0].keys())
        
        # In header
        print("| ".join(f"{h:<20}" for h in headers))
        print("-" * (len(headers) * 22))
        
        # In dữ liệu
        for row in data:
            print("| ".join(f"{str(row.get(h, '')):<20}" for h in headers))
    else:
        print("Không có dữ liệu")

def test_detailed_ohlcv():
    """Test lấy dữ liệu OHLCV chi tiết"""
    print("\n📊 ĐANG TEST: Lấy dữ liệu OHLCV chi tiết cho VIC")
    
    try:
        response = requests.get(f"{BASE_URL}/api/stock/VIC/detailed-ohlcv?days=10")
        data = response.json()
        
        if response.status_code == 200:
            print(f"✅ Thành công! Lấy được {len(data.get('table_data', []))} ngày dữ liệu")
            print(f"📈 Tóm tắt: Khối lượng TB: {data.get('summary', {}).get('avg_volume', 'N/A')}")
            print(f"📊 Phạm vi giá: {data.get('summary', {}).get('price_range', 'N/A')}")
            print(f"💰 Giá đóng cửa mới nhất: {data.get('summary', {}).get('latest_close', 'N/A')}")
            
            # In bảng dữ liệu
            if data.get('table_data'):
                print_table("BẢNG DỮ LIỆU OHLCV CHI TIẾT", data['table_data'])
        else:
            print(f"❌ Lỗi: {data.get('detail', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ Lỗi kết nối: {str(e)}")

def test_shareholder_data():
    """Test lấy thông tin cổ đông"""
    print("\n👥 ĐANG TEST: Lấy thông tin cổ đông cho VIC")
    
    try:
        response = requests.get(f"{BASE_URL}/api/stock/VIC/shareholders")
        data = response.json()
        
        if response.status_code == 200:
            print(f"✅ Thành công! Tìm thấy {len(data.get('table_data', []))} cổ đông")
            print(f"📊 Tổng số cổ đông lớn (>5%): {data.get('summary', {}).get('major_shareholders', 0)}")
            
            # In bảng dữ liệu
            if data.get('table_data'):
                print_table("BẢNG THÔNG TIN CỔ ĐÔNG", data['table_data'])
        else:
            print(f"❌ Lỗi: {data.get('detail', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ Lỗi kết nối: {str(e)}")

def test_management_data():
    """Test lấy thông tin ban lãnh đạo"""
    print("\n👔 ĐANG TEST: Lấy thông tin ban lãnh đạo cho VIC")
    
    try:
        response = requests.get(f"{BASE_URL}/api/stock/VIC/management")
        data = response.json()
        
        if response.status_code == 200:
            print(f"✅ Thành công! Tìm thấy {len(data.get('table_data', []))} thành viên ban lãnh đạo")
            print(f"📊 Tổng số cổ phiếu sở hữu: {data.get('summary', {}).get('total_shares', 'N/A')}")
            
            # In bảng dữ liệu
            if data.get('table_data'):
                print_table("BẢNG THÔNG TIN BAN LÃNH ĐẠO", data['table_data'])
        else:
            print(f"❌ Lỗi: {data.get('detail', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ Lỗi kết nối: {str(e)}")

def test_subsidiaries_data():
    """Test lấy thông tin công ty con"""
    print("\n🏢 ĐANG TEST: Lấy thông tin công ty con cho VIC")
    
    try:
        response = requests.get(f"{BASE_URL}/api/stock/VIC/subsidiaries")
        data = response.json()
        
        if response.status_code == 200:
            print(f"✅ Thành công! Tìm thấy {len(data.get('table_data', []))} công ty con/liên kết")
            print(f"📊 Số công ty con (>50% sở hữu): {data.get('summary', {}).get('total_investment', 'N/A')}")
            
            # In bảng dữ liệu
            if data.get('table_data'):
                print_table("BẢNG THÔNG TIN CÔNG TY CON", data['table_data'])
        else:
            print(f"❌ Lỗi: {data.get('detail', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ Lỗi kết nối: {str(e)}")

def test_comparison_data():
    """Test so sánh nhiều cổ phiếu"""
    print("\n📈 ĐANG TEST: So sánh các cổ phiếu VIC, VNM, FPT")
    
    try:
        payload = {
            "tickers": ["VIC", "VNM", "FPT"],
            "days": 30
        }
        
        response = requests.post(f"{BASE_URL}/api/stocks/compare", json=payload)
        data = response.json()
        
        if response.status_code == 200:
            print(f"✅ Thành công! So sánh {len(data.get('comparison_table', []))} cổ phiếu")
            
            # In bảng so sánh
            if data.get('comparison_table'):
                print_table("BẢNG SO SÁNH CỔ PHIẾU", data['comparison_table'])
            
            # In tóm tắt
            if data.get('summary'):
                summary = data['summary']
                print(f"\n📊 TÓM TẮT SO SÁNH:")
                print(f"🏆 Thực hiện tốt nhất: {summary.get('best_performer', {}).get('Mã CK', 'N/A')}")
                print(f"📊 Biến động nhất: {summary.get('most_volatile', {}).get('Mã CK', 'N/A')}")
                print(f"💰 Khối lượng cao nhất: {summary.get('highest_volume', {}).get('Mã CK', 'N/A')}")
        else:
            print(f"❌ Lỗi: {data.get('detail', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ Lỗi kết nối: {str(e)}")

def test_technical_analysis_with_tables():
    """Test phân tích kỹ thuật với bảng"""
    print("\n📊 ĐANG TEST: Phân tích kỹ thuật với bảng cho VIC")
    
    try:
        response = requests.get(f"{BASE_URL}/api/stock/VIC/technical?period=6M&sma_windows=9,20&rsi_window=14")
        data = response.json()
        
        if response.status_code == 200:
            print(f"✅ Thành công! Phân tích kỹ thuật hoàn thành")
            print(f"📅 Khoảng thời gian: {data.get('analysis_summary', {}).get('date_range', {}).get('start', 'N/A')} đến {data.get('analysis_summary', {}).get('date_range', {}).get('end', 'N/A')}")
            
            # In bảng chỉ số kỹ thuật
            if data.get('table_data'):
                print_table("BẢNG CHỈ SỐ KỸ THUẬT", data['table_data'])
            
            # In phân tích tổng hợp
            if data.get('overall_analysis'):
                print(f"\n📝 PHÂN TÍCH TỔNG HỢP: {data['overall_analysis']}")
        else:
            print(f"❌ Lỗi: {data.get('detail', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ Lỗi kết nối: {str(e)}")

def test_agent_with_enhanced_queries():
    """Test agent với các câu hỏi nâng cao"""
    print("\n🤖 ĐANG TEST: Agent với câu hỏi chi tiết")
    
    queries = [
        "Cho tôi xem bảng giá OHLCV 10 ngày gần nhất của VIC",
        "Cổ đông lớn của VIC là ai?",
        "Ban lãnh đạo VNM gồm những ai?",
        "So sánh VIC và VNM trong 1 tháng qua",
        "Công ty con của FPT có gì?",
        "Phân tích kỹ thuật VIC với SMA9 và SMA20"
    ]
    
    for query in queries:
        print(f"\n❓ Câu hỏi: {query}")
        try:
            payload = {"query": query}
            response = requests.post(f"{BASE_URL}/api/agent", json=payload)
            data = response.json()
            
            if response.status_code == 200:
                print(f"💬 Trả lời: {data.get('answer', 'N/A')}")
                if data.get('ticker_detected'):
                    print(f"📊 Mã CK phát hiện: {data['ticker_detected']}")
            else:
                print(f"❌ Lỗi: {data.get('detail', 'Unknown error')}")
                
        except Exception as e:
            print(f"❌ Lỗi kết nối: {str(e)}")
        
        time.sleep(1)  # Tránh quá tải API

def main():
    """Chạy tất cả các test"""
    print("🚀 BẮT ĐẦU TEST CÁC TÍNH NĂNG NÂNG CAO")
    print("="*60)
    
    # Test các endpoint mới
    test_detailed_ohlcv()
    time.sleep(0.5)
    
    test_shareholder_data()
    time.sleep(0.5)
    
    test_management_data()
    time.sleep(0.5)
    
    test_subsidiaries_data()
    time.sleep(0.5)
    
    test_comparison_data()
    time.sleep(0.5)
    
    test_technical_analysis_with_tables()
    time.sleep(0.5)
    
    # Test agent với câu hỏi nâng cao
    test_agent_with_enhanced_queries()
    
    print("\n" + "="*60)
    print("✅ HOÀN THÀNH TẤT CẢ TEST!")
    print("📝 Kiểm tra kết quả ở trên để đánh giá chức năng")

if __name__ == "__main__":
    main()