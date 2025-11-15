#!/usr/bin/env python3
"""Simple example of using Vietnamese Stock Market Agent"""

import requests

def main():
    base_url = "http://localhost:8000"
    
    print("🎯 VÍ DỤ SỬ DỤNG - Vietnamese Stock Market Agent")
    print("=" * 60)
    
    # 1. Thông tin công ty VIC
    print("\n1️⃣ Thông tin công ty VIC:")
    try:
        response = requests.get(f"{base_url}/api/company/VIC")
        if response.status_code == 200:
            data = response.json()
            print(f"   Mã: {data['ticker']}")
            print(f"   Tên: {data['company_name'] or 'Đang cập nhật'}")
            print(f"   Ngành: {data['industry'] or 'Đang cập nhật'}")
            print(f"   Trạng thái: {data['status']}")
        else:
            print(f"   ❌ Lỗi: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Lỗi kết nối: {e}")
    
    # 2. Dữ liệu giá VNM
    print("\n2️⃣ Dữ liệu giá VNM (3 tháng):")
    try:
        response = requests.get(f"{base_url}/api/stock/VNM/history?period=3M")
        if response.status_code == 200:
            data = response.json()
            print(f"   Giá mới nhất: {data['summary']['latest_close']:,.0f} VND")
            print(f"   Giá cao nhất: {data['summary']['highest_price']:,.0f} VND")
            print(f"   Giá thấp nhất: {data['summary']['lowest_price']:,.0f} VND")
            print(f"   Số ngày: {data['data_points']}")
            print(f"   KL trung bình: {data['summary']['avg_volume']:,.0f} cổ phiếu")
        else:
            print(f"   ❌ Lỗi: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Lỗi kết nối: {e}")
    
    # 3. Phân tích kỹ thuật FPT
    print("\n3️⃣ Phân tích kỹ thuật FPT:")
    try:
        response = requests.get(f"{base_url}/api/stock/FPT/technical")
        if response.status_code == 200:
            data = response.json()
            print("   Chỉ số kỹ thuật:")
            for name, indicator in data['indicators'].items():
                if 'value' in indicator:
                    print(f"     {name}: {indicator['value']}")
            if 'overall_analysis' in data:
                print(f"   Tổng hợp: {data['overall_analysis']}")
        else:
            print(f"   ❌ Lỗi: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Lỗi kết nối: {e}")
    
    # 4. Test AI (nếu có quota)
    print("\n4️⃣ Chat với AI (nếu có quota):")
    try:
        response = requests.post(
            f"{base_url}/api/agent",
            json={"query": "SMA20 của VIC là bao nhiêu?"}
        )
        if response.status_code == 200:
            data = response.json()
            print(f"   Câu hỏi: SMA20 của VIC là bao nhiêu?")
            print(f"   AI trả lời: {data['answer']}")
        else:
            error_data = response.json()
            if 'quota' in str(error_data):
                print("   ⚠️  AI: Hết quota OpenAI (cần nạp thêm credits)")
            else:
                print(f"   ❌ Lỗi AI: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Lỗi kết nối AI: {e}")
    
    print("\n" + "=" * 60)
    print("✅ Hoàn thành! Thử các lệnh sau:")
    print("   python interactive.py  # Chế độ tương tác")
    print("   python demo.py        # Chat với AI")
    print("   python test_api.py    # Test toàn bộ API")

if __name__ == "__main__":
    main()