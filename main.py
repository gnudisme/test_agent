from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Optional, List
import os
from dotenv import load_dotenv
from vietnamese_stock_agent import VietnameseStockAgent
from datetime import datetime
import uvicorn

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Vietnamese Stock Market Agent API",
    description="Agent thông minh hỗ trợ nhà đầu tư chứng khoán Việt Nam",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response models
class QueryRequest(BaseModel):
    query: str
    user_id: Optional[str] = None

class QueryResponse(BaseModel):
    answer: str
    ticker_detected: Optional[str] = None
    timestamp: str
    error: Optional[str] = None

# Initialize agent
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY or OPENAI_API_KEY == "your_openai_api_key_here":
    raise ValueError("OPENAI_API_KEY chưa được cấu hình. Vui lòng thiết lập trong file .env")

agent = VietnameseStockAgent(OPENAI_API_KEY)

@app.get("/")
async def root():
    """Endpoint chính - thông tin API"""
    return {
        "message": "Vietnamese Stock Market Agent API",
        "version": "1.0.0",
        "description": "Agent thông minh hỗ trợ nhà đầu tư chứng khoán Việt Nam",
        "endpoints": {
            "/api/agent": "POST - Gửi câu hỏi và nhận câu trả lời từ agent",
            "/api/company/{ticker}": "GET - Lấy thông tin công ty",
            "/api/stock/{ticker}/history": "GET - Lấy dữ liệu giá lịch sử",
            "/api/stock/{ticker}/technical": "GET - Lấy phân tích kỹ thuật",
            "/api/stock/{ticker}/detailed-ohlcv": "GET - Lấy dữ liệu OHLCV chi tiết",
            "/api/stock/{ticker}/shareholders": "GET - Lấy thông tin cổ đông",
            "/api/stock/{ticker}/management": "GET - Lấy thông tin ban lãnh đạo",
            "/api/stock/{ticker}/subsidiaries": "GET - Lấy thông tin công ty con",
            "/api/stocks/compare": "POST - So sánh nhiều cổ phiếu",
            "/health": "GET - Kiểm tra trạng thái API"
        },
        "features": [
            "Tra cứu thông tin doanh nghiệp theo mã chứng khoán",
            "Lấy dữ liệu giá lịch sử với các bộ lọc thời gian",
            "Tính toán chỉ số phân tích kỹ thuật (SMA, RSI)",
            "Lấy dữ liệu OHLCV chi tiết định dạng bảng",
            "Thông tin cổ đông và ban lãnh đạo",
            "Thông tin công ty con và liên kết",
            "So sánh nhiều cổ phiếu",
            "Trả lời câu hỏi bằng tiếng Việt tự nhiên"
        ]
    }

@app.get("/health")
async def health_check():
    """Kiểm tra trạng thái API"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        "agent_status": "active"
    }

@app.post("/api/agent", response_model=QueryResponse)
async def process_query(request: QueryRequest):
    """
    Gửi câu hỏi cho agent và nhận câu trả lời
    
    Args:
        request: QueryRequest với query là câu hỏi tiếng Việt
        
    Returns:
        QueryResponse với câu trả lời từ agent
    """
    try:
        if not request.query or not request.query.strip():
            raise HTTPException(status_code=400, detail="Câu hỏi không được để trống")
        
        # Xử lý câu hỏi với agent
        result = agent.process_query(request.query)
        
        return QueryResponse(
            answer=result["answer"],
            ticker_detected=result.get("ticker_detected"),
            timestamp=result["timestamp"],
            error=result.get("error")
        )
        
    except Exception as e:
        error_message = f"Lỗi khi xử lý câu hỏi: {str(e)}"
        return QueryResponse(
            answer="Xin lỗi, tôi gặp lỗi khi xử lý câu hỏi của bạn. Vui lòng thử lại sau.",
            ticker_detected=None,
            timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            error=error_message
        )

@app.get("/api/company/{ticker}")
async def get_company_info(ticker: str):
    """
    Lấy thông tin công ty theo mã chứng khoán
    
    Args:
        ticker: Mã chứng khoán (ví dụ: VIC, VNM, FPT)
        
    Returns:
        Thông tin chi tiết về công ty
    """
    try:
        result = agent.vnstock_api.get_company_info(ticker)
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi lấy thông tin công ty: {str(e)}")

@app.get("/api/stock/{ticker}/history")
async def get_stock_history(
    ticker: str,
    period: Optional[str] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None
):
    """
    Lấy dữ liệu giá lịch sử của cổ phiếu
    
    Args:
        ticker: Mã chứng khoán
        period: Khoảng thời gian ('3M', '6M', '1Y', '2Y')
        start_date: Ngày bắt đầu (YYYY-MM-DD)
        end_date: Ngày kết thúc (YYYY-MM-DD)
        
    Returns:
        Dữ liệu giá lịch sử
    """
    try:
        result = agent.vnstock_api.get_stock_price_history(
            ticker=ticker,
            start_date=start_date,
            end_date=end_date,
            period=period
        )
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi lấy dữ liệu giá: {str(e)}")

@app.get("/api/stock/{ticker}/technical")
async def get_technical_analysis(
    ticker: str,
    period: Optional[str] = "6M",
    sma_windows: Optional[str] = "10,20,50",
    rsi_window: Optional[int] = 14
):
    """
    Lấy phân tích kỹ thuật cho cổ phiếu
    
    Args:
        ticker: Mã chứng khoán
        period: Khoảng thời gian ('3M', '6M', '1Y')
        sma_windows: Các kích thước cửa sổ SMA, phân tách bằng dấu phẩy
        rsi_window: Kích thước cửa sổ RSI
        
    Returns:
        Phân tích kỹ thuật với các chỉ số SMA và RSI
    """
    try:
        # Parse SMA windows
        sma_windows_list = [int(x.strip()) for x in sma_windows.split(',')] if sma_windows else [10, 20, 50]
        
        # Lấy dữ liệu giá
        price_data = agent.vnstock_api.get_stock_price_history(
            ticker=ticker,
            period=period
        )
        
        if "error" in price_data:
            raise HTTPException(status_code=404, detail=price_data["error"])
        
        # Tính chỉ số kỹ thuật
        result = agent.technical_analysis.calculate_multiple_indicators(
            price_data=price_data.get('price_data', []),
            sma_windows=sma_windows_list,
            rsi_window=rsi_window
        )
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi tính chỉ số kỹ thuật: {str(e)}")

@app.get("/api/stock/{ticker}/detailed-ohlcv")
async def get_detailed_ohlcv(
    ticker: str,
    days: Optional[int] = 10
):
    """
    Lấy dữ liệu OHLCV chi tiết theo định dạng bảng
    
    Args:
        ticker: Mã chứng khoán
        days: Số ngày dữ liệu (mặc định 10 ngày)
        
    Returns:
        Dữ liệu OHLCV định dạng bảng với thông tin tóm tắt
    """
    try:
        result = agent.vnstock_api.get_detailed_ohlcv_data(ticker, days)
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi lấy dữ liệu OHLCV: {str(e)}")

@app.get("/api/stock/{ticker}/shareholders")
async def get_shareholders(ticker: str):
    """
    Lấy thông tin cổ đông của công ty
    
    Args:
        ticker: Mã chứng khoán
        
    Returns:
        Thông tin cổ đông định dạng bảng
    """
    try:
        result = agent.vnstock_api.get_shareholder_data(ticker)
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi lấy thông tin cổ đông: {str(e)}")

@app.get("/api/stock/{ticker}/management")
async def get_management(ticker: str):
    """
    Lấy thông tin ban lãnh đạo công ty
    
    Args:
        ticker: Mã chứng khoán
        
    Returns:
        Thông tin ban lãnh đạo định dạng bảng
    """
    try:
        result = agent.vnstock_api.get_management_data(ticker)
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi lấy thông tin ban lãnh đạo: {str(e)}")

@app.get("/api/stock/{ticker}/subsidiaries")
async def get_subsidiaries(ticker: str):
    """
    Lấy thông tin công ty con và công ty liên kết
    
    Args:
        ticker: Mã chứng khoán
        
    Returns:
        Thông tin công ty con định dạng bảng
    """
    try:
        result = agent.vnstock_api.get_subsidiaries_data(ticker)
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi lấy thông tin công ty con: {str(e)}")

class CompareRequest(BaseModel):
    tickers: List[str]
    days: Optional[int] = 30

@app.post("/api/stocks/compare")
async def compare_stocks(request: CompareRequest):
    """
    So sánh nhiều cổ phiếu
    
    Args:
        request: CompareRequest với danh sách mã chứng khoán và số ngày
        
    Returns:
        Bảng so sánh các chỉ số giữa các cổ phiếu
    """
    try:
        if not request.tickers or len(request.tickers) < 2:
            raise HTTPException(status_code=400, detail="Cần ít nhất 2 mã chứng khoán để so sánh")
        
        result = agent.vnstock_api.compare_stocks(request.tickers, request.days)
        
        if "error" in result:
            raise HTTPException(status_code=404, detail=result["error"])
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi khi so sánh cổ phiếu: {str(e)}")

if __name__ == "__main__":
    # Chạy server
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    debug = os.getenv("DEBUG", "False").lower() == "true"
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=debug,
        log_level="info"
    )