#!/usr/bin/env python3
"""
Demo script showcasing the enhanced Vietnamese Stock Market Agent
with comprehensive data retrieval and detailed table formatting
"""

from vnstock_client import VnStockAPI
import json

def print_table(title, data):
    """Print formatted table"""
    print(f"\n{'='*80}")
    print(f"📊 {title}")
    print(f"{'='*80}")
    
    if isinstance(data, list) and len(data) > 0:
        # Print headers
        headers = list(data[0].keys())
        print("| ".join(f"{h:<25}" for h in headers))
        print("-" * (len(headers) * 27))
        
        # Print data rows
        for row in data:
            print("| ".join(f"{str(row.get(h, '')):<25}" for h in headers))
    else:
        print("Không có dữ liệu")

def demo_enhanced_features():
    """Demonstrate all enhanced features"""
    print("🚀 VIETNAMESE STOCK MARKET AGENT - ENHANCED FEATURES DEMO")
    print("="*80)
    
    api = VnStockAPI()
    
    # 1. Detailed OHLCV Data
    print("\n📈 1. DETAILED OHLCV DATA (5 days)")
    print("-" * 50)
    result = api.get_detailed_ohlcv_data('VIC', 5)
    if result.get('table_data'):
        print_table(f"OHLCV Data for {result['ticker']}", result['table_data'])
        print(f"📊 Summary: Avg Volume: {result['summary']['avg_volume']}, Price Range: {result['summary']['price_range']}")
    
    # 2. Shareholder Information
    print("\n👥 2. SHAREHOLDER INFORMATION")
    print("-" * 50)
    result = api.get_shareholder_data('VIC')
    if result.get('table_data'):
        print_table(f"Shareholders of {result['ticker']}", result['table_data'])
        print(f"📊 Summary: {result['summary']['total_shareholders']} shareholders, {result['summary']['major_shareholders']} major shareholders")
    
    # 3. Management Information
    print("\n👔 3. MANAGEMENT INFORMATION")
    print("-" * 50)
    result = api.get_management_data('VIC')
    if result.get('table_data'):
        print_table(f"Management of {result['ticker']}", result['table_data'])
        print(f"📊 Summary: {result['summary']['total_officers']} officers, Total shares: {result['summary']['total_shares']}")
    
    # 4. Subsidiaries Information
    print("\n🏢 4. SUBSIDIARIES INFORMATION")
    print("-" * 50)
    result = api.get_subsidiaries_data('VIC')
    if result.get('table_data'):
        print_table(f"Subsidiaries of {result['ticker']}", result['table_data'])
        print(f"📊 Summary: {result['summary']['total_subsidiaries']} subsidiaries, {result['summary']['total_investment']}")
    
    # 5. Stock Comparison
    print("\n📊 5. STOCK COMPARISON (VIC vs VNM vs FPT)")
    print("-" * 50)
    result = api.compare_stocks(['VIC', 'VNM', 'FPT'], 30)
    if result.get('comparison_table'):
        print_table("Stock Comparison", result['comparison_table'])
        summary = result['summary']
        print(f"🏆 Best performer: {summary['best_performer']['Mã CK']}")
        print(f"📈 Most volatile: {summary['most_volatile']['Mã CK']}")
        print(f"💰 Highest volume: {summary['highest_volume']['Mã CK']}")
    
    print("\n" + "="*80)
    print("✅ ENHANCED FEATURES DEMO COMPLETED!")
    print("📝 All data is formatted as detailed Vietnamese tables as requested")

if __name__ == "__main__":
    demo_enhanced_features()