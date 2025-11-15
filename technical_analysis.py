import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from datetime import datetime

class TechnicalAnalysis:
    """Class for calculating technical analysis indicators"""
    
    def __init__(self):
        pass
    
    def calculate_sma(self, price_data: List[Dict], window_size: int = 20) -> Dict:
        """
        Tính Simple Moving Average (SMA)
        
        Args:
            price_data: Danh sách dữ liệu giá với các dict chứa 'close' và 'date'
            window_size: Kích thước cửa sổ tính trung bình
            
        Returns:
            Dict chứa SMA và thông tin liên quan
        """
        try:
            if len(price_data) < window_size:
                return {"error": f"Không đủ dữ liệu để tính SMA{window_size}. Cần ít nhất {window_size} điểm dữ liệu."}
            
            # Chuyển đổi sang DataFrame
            df = pd.DataFrame(price_data)
            df['date'] = pd.to_datetime(df['date'])
            df = df.sort_values('date')
            
            # Tính SMA
            df[f'SMA_{window_size}'] = df['close'].rolling(window=window_size).mean()
            
            # Lấy giá trị SMA mới nhất
            latest_sma = df[f'SMA_{window_size}'].iloc[-1]
            current_price = df['close'].iloc[-1]
            
            # Phân tích xu hướng
            trend = "Tăng" if current_price > latest_sma else "Giảm" if current_price < latest_sma else "Bằng"
            
            return {
                "indicator": f"SMA{window_size}",
                "value": round(float(latest_sma), 2) if not pd.isna(latest_sma) else None,
                "current_price": round(float(current_price), 2),
                "trend_analysis": f"Giá hiện tại {trend.lower()} so với SMA{window_size}",
                "data_points_used": len(price_data),
                "window_size": window_size,
                "last_updated": df['date'].iloc[-1].strftime('%Y-%m-%d')
            }
            
        except Exception as e:
            return {"error": f"Lỗi khi tính SMA: {str(e)}"}
    
    def calculate_rsi(self, price_data: List[Dict], window_size: int = 14) -> Dict:
        """
        Tính Relative Strength Index (RSI)
        
        Args:
            price_data: Danh sách dữ liệu giá với các dict chứa 'close' và 'date'
            window_size: Kích thước cửa sổ tính RSI
            
        Returns:
            Dict chứa RSI và thông tin liên quan
        """
        try:
            if len(price_data) < window_size + 1:
                return {"error": f"Không đủ dữ liệu để tính RSI. Cần ít nhất {window_size + 1} điểm dữ liệu."}
            
            # Chuyển đổi sang DataFrame
            df = pd.DataFrame(price_data)
            df['date'] = pd.to_datetime(df['date'])
            df = df.sort_values('date')
            
            # Tính thay đổi giá
            df['price_change'] = df['close'].diff()
            
            # Tách thành giá tăng và giá giảm
            df['gain'] = np.where(df['price_change'] > 0, df['price_change'], 0)
            df['loss'] = np.where(df['price_change'] < 0, -df['price_change'], 0)
            
            # Tính trung bình giá tăng và giảm
            df['avg_gain'] = df['gain'].rolling(window=window_size).mean()
            df['avg_loss'] = df['loss'].rolling(window=window_size).mean()
            
            # Tính RS và RSI
            df['rs'] = df['avg_gain'] / df['avg_loss']
            df['rsi'] = 100 - (100 / (1 + df['rs']))
            
            # Lấy giá trị RSI mới nhất
            latest_rsi = df['rsi'].iloc[-1]
            
            # Phân tích tín hiệu
            if pd.isna(latest_rsi):
                signal = "Không xác định"
            elif latest_rsi > 70:
                signal = "Quá mua (có thể điều chỉnh giảm)"
            elif latest_rsi < 30:
                signal = "Quá bán (có thể phục hồi tăng)"
            else:
                signal = "Trung tính"
            
            return {
                "indicator": f"RSI{window_size}",
                "value": round(float(latest_rsi), 2) if not pd.isna(latest_rsi) else None,
                "signal": signal,
                "interpretation": self._get_rsi_interpretation(latest_rsi),
                "data_points_used": len(price_data),
                "window_size": window_size,
                "last_updated": df['date'].iloc[-1].strftime('%Y-%m-%d')
            }
            
        except Exception as e:
            return {"error": f"Lỗi khi tính RSI: {str(e)}"}
    
    def calculate_multiple_indicators(self, price_data: List[Dict], sma_windows: List[int] = None, 
                                    rsi_window: int = 14) -> Dict:
        """
        Tính nhiều chỉ số kỹ thuật cùng lúc
        
        Args:
            price_data: Danh sách dữ liệu giá
            sma_windows: Danh sách các kích thước cửa sổ SMA
            rsi_window: Kích thước cửa sổ RSI
            
        Returns:
            Dict chứa tất cả các chỉ số
        """
        if sma_windows is None:
            sma_windows = [10, 20, 50]
        
        results = {
            "analysis_summary": {
                "data_points": len(price_data),
                "date_range": {
                    "start": price_data[0]['date'] if price_data else None,
                    "end": price_data[-1]['date'] if price_data else None
                }
            },
            "indicators": {},
            "table_data": []
        }
        
        # Tính các SMA
        for window in sma_windows:
            sma_result = self.calculate_sma(price_data, window)
            if "error" not in sma_result:
                results["indicators"][f"SMA{window}"] = sma_result
                # Add to table data
                results["table_data"].append({
                    "Chỉ số": f"SMA{window}",
                    "Giá trị": f"{sma_result['value']:,.2f}" if sma_result['value'] else "N/A",
                    "Giá hiện tại": f"{sma_result['current_price']:,.2f}",
                    "Phân tích": sma_result['trend_analysis'],
                    "Cập nhật": sma_result['last_updated']
                })
            else:
                results["indicators"][f"SMA{window}"] = {"error": sma_result["error"]}
                results["table_data"].append({
                    "Chỉ số": f"SMA{window}",
                    "Giá trị": "Lỗi",
                    "Giá hiện tại": "N/A",
                    "Phân tích": sma_result["error"],
                    "Cập nhật": "N/A"
                })
        
        # Tính RSI
        rsi_result = self.calculate_rsi(price_data, rsi_window)
        if "error" not in rsi_result:
            results["indicators"][f"RSI{rsi_window}"] = rsi_result
            # Add to table data
            results["table_data"].append({
                "Chỉ số": f"RSI{rsi_window}",
                "Giá trị": f"{rsi_result['value']:,.2f}" if rsi_result['value'] else "N/A",
                "Giá hiện tại": "N/A",
                "Phân tích": rsi_result['signal'],
                "Cập nhật": rsi_result['last_updated']
            })
        else:
            results["indicators"][f"RSI{rsi_window}"] = {"error": rsi_result["error"]}
            results["table_data"].append({
                "Chỉ số": f"RSI{rsi_window}",
                "Giá trị": "Lỗi",
                "Giá hiện tại": "N/A",
                "Phân tích": rsi_result["error"],
                "Cập nhật": "N/A"
            })
        
        # Phân tích tổng hợp
        results["overall_analysis"] = self._generate_overall_analysis(results["indicators"])
        
        return results
    
    def _get_rsi_interpretation(self, rsi_value: float) -> str:
        """Phân tích ý nghĩa của RSI"""
        if pd.isna(rsi_value):
            return "Không thể tính toán RSI"
        elif rsi_value > 80:
            return "RSI > 80: Thị trường đang quá mua mạnh, có thể điều chỉnh giảm"
        elif rsi_value > 70:
            return "RSI > 70: Thị trường đang quá mua, cẩn thận điều chỉnh"
        elif rsi_value < 20:
            return "RSI < 20: Thị trường đang quá bán mạnh, có thể phục hồi"
        elif rsi_value < 30:
            return "RSI < 30: Thị trường đang quá bán, có thể tăng trở lại"
        elif rsi_value > 50:
            return "RSI > 50: Xu hướng tăng đang mạnh hơn"
        else:
            return "RSI < 50: Xu hướng giảm đang mạnh hơn"
    
    def _generate_overall_analysis(self, indicators: Dict) -> str:
        """Tạo phân tích tổng hợp từ các chỉ số"""
        analysis_parts = []
        
        # Phân tích SMA
        sma_indicators = {k: v for k, v in indicators.items() if k.startswith('SMA') and "error" not in v}
        if sma_indicators:
            current_price = None
            for sma_key, sma_data in sma_indicators.items():
                if current_price is None and "current_price" in sma_data:
                    current_price = sma_data["current_price"]
                
                if "value" in sma_data and sma_data["value"] is not None:
                    analysis_parts.append(f"{sma_key}: {sma_data['value']:.2f}")
        
        # Phân tích RSI
        rsi_indicators = {k: v for k, v in indicators.items() if k.startswith('RSI') and "error" not in v}
        for rsi_key, rsi_data in rsi_indicators.items():
            if "value" in rsi_data and rsi_data["value"] is not None:
                analysis_parts.append(f"{rsi_key}: {rsi_data['value']:.2f} ({rsi_data.get('signal', '')})")
        
        return "; ".join(analysis_parts) if analysis_parts else "Không có đủ dữ liệu để phân tích"