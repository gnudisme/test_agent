import os
import json
import re
from typing import Dict, List, Optional
from datetime import datetime, timedelta
from langchain.agents import Tool, AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from vnstock_client import VnStockAPI
from technical_analysis import TechnicalAnalysis

class VietnameseStockAgent:
    """Agent thông minh hỗ trợ nhà đầu tư chứng khoán Việt Nam"""
    
    def __init__(self, openai_api_key: str):
        self.llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0.1,
            openai_api_key=openai_api_key
        )
        
        self.vnstock_api = VnStockAPI()
        self.technical_analysis = TechnicalAnalysis()
        
        # Tạo các công cụ cho agent
        self.tools = self._create_tools()
        
        # Tạo prompt template cho agent
        self.prompt = self._create_prompt()
        
        # Tạo agent
        self.agent = create_react_agent(self.llm, self.tools, self.prompt)
        
        # Tạo executor với memory
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True,
            max_iterations=3,
            handle_parsing_errors=True
        )
    
    def _create_tools(self) -> List[Tool]:
        """Tạo danh sách các công cụ cho agent"""
        
        tools = [
            Tool(
                name="Fetch_Trading_Data",
                func=self._fetch_trading_data,
                description="""
                Lấy dữ liệu giao dịch và giá lịch sử của cổ phiếu.
                Input: JSON string với các tham số:
                - ticker: mã chứng khoán (bắt buộc)
                - start_date: ngày bắt đầu (YYYY-MM-DD, tùy chọn)
                - end_date: ngày kết thúc (YYYY-MM-DD, tùy chọn)
                - period: khoảng thời gian ('3M', '6M', '1Y', '2Y', tùy chọn)
                Ví dụ: '{"ticker": "VIC", "period": "6M"}'
                """
            ),
            
            Tool(
                name="Company_Info",
                func=self._get_company_info,
                description="""
                Lấy thông tin chi tiết về công ty theo mã chứng khoán.
                Input: mã chứng khoán (ví dụ: 'VIC', 'VNM', 'FPT')
                """
            ),
            
            Tool(
                name="Technical_Analysis",
                func=self._calculate_technical_indicators,
                description="""
                Tính toán các chỉ số phân tích kỹ thuật như SMA và RSI.
                Input: JSON string với các tham số:
                - ticker: mã chứng khoán (bắt buộc)
                - indicators: danh sách chỉ số cần tính ['SMA', 'RSI'] (tùy chọn)
                - sma_windows: danh sách kích thước cửa sổ SMA [10, 20, 50] (tùy chọn)
                - rsi_window: kích thước cửa sổ RSI (mặc định 14)
                - period: khoảng thời gian lấy dữ liệu ('3M', '6M', '1Y') (tùy chọn)
                Ví dụ: '{"ticker": "VIC", "indicators": ["SMA", "RSI"], "period": "6M"}'
                """
            ),
            
            Tool(
                name="Current_Price",
                func=self._get_current_price,
                description="""
                Lấy giá hiện tại và thông tin giao dịch mới nhất của cổ phiếu.
                Input: mã chứng khoán (ví dụ: 'VIC', 'VNM', 'FPT')
                """
            ),
            
            Tool(
                name="Detailed_OHLCV",
                func=self._get_detailed_ohlcv,
                description="""
                Lấy dữ liệu OHLCV chi tiết theo định dạng bảng.
                Input: JSON string với các tham số:
                - ticker: mã chứng khoán (bắt buộc)
                - days: số ngày dữ liệu (mặc định 10)
                Ví dụ: '{"ticker": "VIC", "days": 10}'
                """
            ),
            
            Tool(
                name="Shareholder_Info",
                func=self._get_shareholder_info,
                description="""
                Lấy thông tin cổ đông của công ty theo mã chứng khoán.
                Input: mã chứng khoán (ví dụ: 'VIC', 'VNM', 'FPT')
                """
            ),
            
            Tool(
                name="Management_Info",
                func=self._get_management_info,
                description="""
                Lấy thông tin ban lãnh đạo công ty theo mã chứng khoán.
                Input: mã chứng khoán (ví dụ: 'VIC', 'VNM', 'FPT')
                """
            ),
            
            Tool(
                name="Subsidiaries_Info",
                func=self._get_subsidiaries_info,
                description="""
                Lấy thông tin công ty con và công ty liên kết theo mã chứng khoán.
                Input: mã chứng khoán (ví dụ: 'VIC', 'VNM', 'FPT')
                """
            ),
            
            Tool(
                name="Compare_Stocks",
                func=self._compare_stocks,
                description="""
                So sánh nhiều cổ phiếu với nhau.
                Input: JSON string với các tham số:
                - tickers: danh sách mã chứng khoán (bắt buộc)
                - days: số ngày dữ liệu để so sánh (mặc định 30)
                Ví dụ: '{"tickers": ["VIC", "VNM", "FPT"], "days": 30}'
                """
            )
        ]
        
        return tools
    
    def _create_prompt(self) -> PromptTemplate:
        """Tạo prompt template cho agent"""
        
        template = """Bạn là một chuyên gia phân tích chứng khoán thị trường Việt Nam, có khả năng trả lời các câu hỏi bằng tiếng Việt về cổ phiếu, thị trường và phân tích kỹ thuật.

Bạn có quyền truy cập vào các công cụ sau để lấy thông tin thị trường thời gian thực:

{tools}

Sử dụng định dạng sau:

Question: câu hỏi đầu vào mà bạn cần trả lời
Thought: bạn nên luôn suy nghĩ về điều cần làm
Action: hành động cần thực hiện, phải là một trong [{tool_names}]
Action Input: đầu vào cho hành động
Observation: kết quả của hành động
... (lặp lại Thought/Action/Action Input/Observable nhiều lần nếu cần)
Thought: Tôi biết câu trả lời cuối cùng
Final Answer: câu trả lời cuối cùng bằng tiếng Việt

Bắt đầu!

Lịch sử hội thoại:
{chat_history}

Question: {input}
Thought:{agent_scratchpad}"""

        return PromptTemplate(
            template=template,
            input_variables=["input", "chat_history", "agent_scratchpad"],
            partial_variables={
                "tools": self._format_tools(),
                "tool_names": ", ".join([tool.name for tool in self.tools])
            }
        )
    
    def _format_tools(self) -> str:
        """Format tool descriptions for the prompt"""
        tool_strings = []
        for tool in self.tools:
            tool_strings.append(f"{tool.name}: {tool.description}")
        return "\n".join(tool_strings)
    
    def _extract_ticker(self, text: str) -> Optional[str]:
        """Trích xuất mã chứng khoán từ văn bản"""
        # Tìm mã chứng khoán (thường là 3 chữ cái viết hoa)
        pattern = r'\b[A-Z]{3}\b'
        matches = re.findall(pattern, text.upper())
        
        # Các mã chứng khoán phổ biến ở Việt Nam
        common_tickers = ['VIC', 'VNM', 'FPT', 'VCB', 'CTG', 'BID', 'ACB', 'TCB', 'HPG', 'MSN', 'SAB', 'BVH', 'GAS', 'POW', 'PLX', 'VRE', 'KDH', 'NVL', 'DXG', 'VHM']
        
        for match in matches:
            if match in common_tickers:
                return match
        
        # Nếu không tìm thấy trong danh sách phổ biến, trả về mã đầu tiên tìm thấy
        return matches[0] if matches else None
    
    def _fetch_trading_data(self, input_str: str) -> str:
        """Lấy dữ liệu giao dịch"""
        try:
            params = json.loads(input_str)
            ticker = params.get('ticker')
            
            if not ticker:
                return "Thiếu tham số ticker"
            
            # Lấy dữ liệu giá lịch sử
            result = self.vnstock_api.get_stock_price_history(
                ticker=ticker,
                start_date=params.get('start_date'),
                end_date=params.get('end_date'),
                period=params.get('period')
            )
            
            return json.dumps(result, ensure_ascii=False, indent=2)
            
        except Exception as e:
            return f"Lỗi khi lấy dữ liệu giao dịch: {str(e)}"
    
    def _get_company_info(self, ticker: str) -> str:
        """Lấy thông tin công ty"""
        try:
            result = self.vnstock_api.get_company_info(ticker)
            return json.dumps(result, ensure_ascii=False, indent=2)
            
        except Exception as e:
            return f"Lỗi khi lấy thông tin công ty: {str(e)}"
    
    def _calculate_technical_indicators(self, input_str: str) -> str:
        """Tính toán chỉ số kỹ thuật"""
        try:
            params = json.loads(input_str)
            ticker = params.get('ticker')
            
            if not ticker:
                return "Thiếu tham số ticker"
            
            # Lấy dữ liệu giá trước
            price_data = self.vnstock_api.get_stock_price_history(
                ticker=ticker,
                period=params.get('period', '6M')
            )
            
            if "error" in price_data:
                return json.dumps(price_data, ensure_ascii=False)
            
            # Tính các chỉ số kỹ thuật
            result = self.technical_analysis.calculate_multiple_indicators(
                price_data=price_data.get('price_data', []),
                sma_windows=params.get('sma_windows', [10, 20, 50]),
                rsi_window=params.get('rsi_window', 14)
            )
            
            return json.dumps(result, ensure_ascii=False, indent=2)
            
        except Exception as e:
            return f"Lỗi khi tính chỉ số kỹ thuật: {str(e)}"
    
    def _get_current_price(self, ticker: str) -> str:
        """Lấy giá hiện tại"""
        try:
            result = self.vnstock_api.get_current_price(ticker)
            return json.dumps(result, ensure_ascii=False, indent=2)
            
        except Exception as e:
            return f"Lỗi khi lấy giá hiện tại: {str(e)}"
    
    def _get_detailed_ohlcv(self, input_str: str) -> str:
        """Lấy dữ liệu OHLCV chi tiết"""
        try:
            params = json.loads(input_str)
            ticker = params.get('ticker')
            days = params.get('days', 10)
            
            if not ticker:
                return "Thiếu tham số ticker"
            
            result = self.vnstock_api.get_detailed_ohlcv_data(ticker, days)
            
            # Format kết quả theo định dạng bảng
            if result.get('status') == 'success' or result.get('status') == 'mock_data':
                table_data = result.get('table_data', [])
                summary = result.get('summary', {})
                
                formatted_result = {
                    "ticker": ticker,
                    "data_type": "OHLCV Chi Tiết",
                    "table_data": table_data,
                    "summary": summary,
                    "status": result.get('status')
                }
                
                return json.dumps(formatted_result, ensure_ascii=False, indent=2)
            else:
                return json.dumps(result, ensure_ascii=False, indent=2)
                
        except Exception as e:
            return f"Lỗi khi lấy dữ liệu OHLCV chi tiết: {str(e)}"
    
    def _get_shareholder_info(self, ticker: str) -> str:
        """Lấy thông tin cổ đông"""
        try:
            result = self.vnstock_api.get_shareholder_data(ticker)
            
            # Format kết quả theo định dạng bảng
            if result.get('status') == 'success' or result.get('status') == 'mock_data':
                table_data = result.get('table_data', [])
                summary = result.get('summary', {})
                
                formatted_result = {
                    "ticker": ticker,
                    "data_type": "Thông Tin Cổ Đông",
                    "table_data": table_data,
                    "summary": summary,
                    "status": result.get('status')
                }
                
                return json.dumps(formatted_result, ensure_ascii=False, indent=2)
            else:
                return json.dumps(result, ensure_ascii=False, indent=2)
                
        except Exception as e:
            return f"Lỗi khi lấy thông tin cổ đông: {str(e)}"
    
    def _get_management_info(self, ticker: str) -> str:
        """Lấy thông tin ban lãnh đạo"""
        try:
            result = self.vnstock_api.get_management_data(ticker)
            
            # Format kết quả theo định dạng bảng
            if result.get('status') == 'success' or result.get('status') == 'mock_data':
                table_data = result.get('table_data', [])
                summary = result.get('summary', {})
                
                formatted_result = {
                    "ticker": ticker,
                    "data_type": "Thông Tin Ban Lãnh Đạo",
                    "table_data": table_data,
                    "summary": summary,
                    "status": result.get('status')
                }
                
                return json.dumps(formatted_result, ensure_ascii=False, indent=2)
            else:
                return json.dumps(result, ensure_ascii=False, indent=2)
                
        except Exception as e:
            return f"Lỗi khi lấy thông tin ban lãnh đạo: {str(e)}"
    
    def _get_subsidiaries_info(self, ticker: str) -> str:
        """Lấy thông tin công ty con"""
        try:
            result = self.vnstock_api.get_subsidiaries_data(ticker)
            
            # Format kết quả theo định dạng bảng
            if result.get('status') == 'success' or result.get('status') == 'mock_data':
                table_data = result.get('table_data', [])
                summary = result.get('summary', {})
                
                formatted_result = {
                    "ticker": ticker,
                    "data_type": "Thông Tin Công Ty Con",
                    "table_data": table_data,
                    "summary": summary,
                    "status": result.get('status')
                }
                
                return json.dumps(formatted_result, ensure_ascii=False, indent=2)
            else:
                return json.dumps(result, ensure_ascii=False, indent=2)
                
        except Exception as e:
            return f"Lỗi khi lấy thông tin công ty con: {str(e)}"
    
    def _compare_stocks(self, input_str: str) -> str:
        """So sánh nhiều cổ phiếu"""
        try:
            params = json.loads(input_str)
            tickers = params.get('tickers', [])
            days = params.get('days', 30)
            
            if not tickers or len(tickers) < 2:
                return "Cần ít nhất 2 mã chứng khoán để so sánh"
            
            result = self.vnstock_api.compare_stocks(tickers, days)
            
            # Format kết quả theo định dạng bảng
            if result.get('status') == 'success' or result.get('status') == 'mock_data':
                comparison_table = result.get('comparison_table', [])
                summary = result.get('summary', {})
                
                formatted_result = {
                    "tickers": tickers,
                    "data_type": "So Sánh Cổ Phiếu",
                    "comparison_table": comparison_table,
                    "summary": summary,
                    "status": result.get('status')
                }
                
                return json.dumps(formatted_result, ensure_ascii=False, indent=2)
            else:
                return json.dumps(result, ensure_ascii=False, indent=2)
                
        except Exception as e:
            return f"Lỗi khi so sánh cổ phiếu: {str(e)}"
    
    def process_query(self, query: str) -> Dict:
        """Xử lý câu hỏi của người dùng"""
        try:
            # Trích xuất mã chứng khoán nếu có
            ticker = self._extract_ticker(query)
            
            # Thêm ngữ cảnh về mã chứng khoán vào prompt nếu tìm thấy
            if ticker:
                enhanced_query = f"{query} (Mã chứng khoán: {ticker})"
            else:
                enhanced_query = query
            
            # Chạy agent
            response = self.agent_executor.invoke({"input": enhanced_query})
            
            return {
                "answer": response["output"],
                "ticker_detected": ticker,
                "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
        except Exception as e:
            return {
                "answer": f"Xin lỗi, tôi gặp lỗi khi xử lý câu hỏi của bạn: {str(e)}",
                "error": str(e),
                "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }