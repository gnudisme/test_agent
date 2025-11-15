#!/usr/bin/env python3
"""
Demo script cho Vietnamese Stock Market Agent
Chạy script này để test agent trực tiếp mà không cần chạy server
"""

import os
import sys
from dotenv import load_dotenv
from vietnamese_stock_agent import VietnameseStockAgent

def main():
    # Load environment variables
    load_dotenv()
    
    # Kiểm tra API key
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key or openai_api_key == "your_openai_api_key_here":
        print("❌ Lỗi: OPENAI_API_KEY chưa được cấu hình!")
        print("Hãy copy .env.example thành .env và thêm API key của bạn")
        sys.exit(1)
    
    print("🚀 Khởi động Vietnamese Stock Market Agent...")
    print("="*60)
    
    # Khởi tạo agent
    try:
        agent = VietnameseStockAgent(openai_api_key)
        print("✅ Agent đã sẵn sàng!")
    except Exception as e:
        print(f"❌ Lỗi khởi tạo agent: {str(e)}")
        sys.exit(1)
    
    print("\n📋 Các câu hỏi mẫu bạn có thể thử:")
    sample_questions = [
        "Cho tôi biết thông tin về công ty VIC",
        "Phân tích kỹ thuật cho cổ phiếu FPT",
        "Giá VNM gần đây thế nào?",
        "Chỉ số RSI của HPG là bao nhiêu?",
        "Có nên mua VCB lúc này không?"
    ]
    
    for i, question in enumerate(sample_questions, 1):
        print(f"{i}. {question}")
    
    print("\n💡 Gõ 'quit' hoặc 'exit' để thoát")
    print("="*60)
    
    # Vòng lặp chat
    while True:
        try:
            # Nhập câu hỏi
            question = input("\n🤔 Nhập câu hỏi của bạn: ").strip()
            
            # Kiểm tra thoát
            if question.lower() in ['quit', 'exit', 'thoát']:
                print("👋 Tạm biệt! Cảm ơn bạn đã sử dụng agent.")
                break
            
            # Kiểm tra câu hỏi trống
            if not question:
                print("⚠️  Vui lòng nhập câu hỏi!")
                continue
            
            # Xử lý câu hỏi
            print("\n⏳ Đang xử lý câu hỏi...")
            result = agent.process_query(question)
            
            # Hiển thị kết quả
            print(f"\n🤖 Agent trả lời:")
            print(f"{result['answer']}")
            
            if result.get('ticker_detected'):
                print(f"📈 Mã chứng khoán phát hiện: {result['ticker_detected']}")
            
            print(f"⏰ Thời gian: {result['timestamp']}")
            
        except KeyboardInterrupt:
            print("\n\n👋 Tạm biệt! Cảm ơn bạn đã sử dụng agent.")
            break
        except Exception as e:
            print(f"❌ Lỗi: {str(e)}")
            print("Vui lòng thử lại hoặc kiểm tra kết nối.")

if __name__ == "__main__":
    main()