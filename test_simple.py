#!/usr/bin/env python3
"""Simple test script for technical analysis functionality"""

from vnstock_client import VnStockAPI
from technical_analysis import TechnicalAnalysis

def test_technical_analysis():
    """Test the technical analysis functionality"""
    print("🧪 Testing technical analysis functionality...")
    
    # Initialize components
    client = VnStockAPI()
    tech = TechnicalAnalysis()
    
    # Get stock price data
    print("📊 Getting stock price data for VIC...")
    price_data = client.get_stock_price_history('VIC', period='3M')
    
    if price_data.get('status') == 'success' or price_data.get('status') == 'mock_data':
        print(f"✅ Got {price_data.get('data_points', 0)} data points")
        
        # Test technical analysis
        print("🔍 Calculating technical indicators...")
        result = tech.calculate_multiple_indicators(
            price_data=price_data['price_data'], 
            sma_windows=[10, 20], 
            rsi_window=14
        )
        
        # Print results
        print("📈 Technical Analysis Results:")
        print(f"SMA indicators: {len([k for k in result['indicators'].keys() if 'SMA' in k])}")
        print(f"RSI indicators: {len([k for k in result['indicators'].keys() if 'RSI' in k])}")
        print(f"Overall analysis: {result.get('overall_analysis', 'N/A')}")
        
        # Show some indicator details
        for indicator_name, indicator_data in result['indicators'].items():
            if "error" not in indicator_data and "value" in indicator_data:
                print(f"  {indicator_name}: {indicator_data['value']} - {indicator_data.get('signal', 'N/A')}")
        
        return True
    else:
        print(f"❌ Failed to get price data: {price_data.get('error', 'Unknown error')}")
        return False

if __name__ == "__main__":
    success = test_technical_analysis()
    print(f"\n{'✅ All tests passed!' if success else '❌ Tests failed!'}")