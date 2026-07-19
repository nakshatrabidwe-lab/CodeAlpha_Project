def run_portfolio_tracker():
    # Hardcoded valuation catalog
    MARKET_PRICES = {
        "AAPL": 180.50,
        "TSLA": 250.00,
        "NVDA": 480.25,
        "MSFT": 420.10,
        "AMZN": 175.80
    }
    
    user_portfolio = {}
    
    print("--- Stock Portfolio Analyzer ---")
    print("Available tickers to track:", ", ".join(MARKET_PRICES.keys()))
    
    while True:
        ticker = input("\nEnter stock ticker (or type 'done' to calculate): ").strip().upper()
        if ticker == 'DONE':
            break
            
        if ticker not in MARKET_PRICES:
            print("Ticker not found in our system. Please try a valid listed stock.")
            continue
            
        try:
            shares_count = int(input(f"Enter the number of shares held for {ticker}: "))
            if shares_count < 0:
                print("Quantity cannot be negative.")
                continue
            # Accumulate shares if entered multiple times
            user_portfolio[ticker] = user_portfolio.get(ticker, 0) + shares_count
        except ValueError:
            print("⚠️ Invalid input. Please enter a whole integer for share quantity.")

    # Calculate and compile results
    print("\n" + "="*35)
    print(f"{'STOCK':<10}{'SHARES':<10}{'PRICE':<10}{'TOTAL VALUE':<10}")
    print("="*35)
    
    grand_total = 0.0
    report_lines = ["--- Portfolio Breakdown Report ---"]
    
    for ticker, shares in user_portfolio.items():
        unit_price = MARKET_PRICES[ticker]
        holding_value = shares * unit_price
        grand_total += holding_value
        
        display_row = f"{ticker:<10}{shares:<10}${unit_price:<9.2f}${holding_value:<9.2f}"
        print(display_row)
        report_lines.append(display_row)
        
    summary_text = f"\nAggregate Portfolio Evaluation: ${grand_total:,.2f}"
    print("="*35)
    print(summary_text)
    report_lines.append(summary_text)
    
    # Save output to a file
    try:
        with open("portfolio_summary.txt", "w") as report_file:
            report_file.write("\n".join(report_lines))
        print("\n💾 Your statement has been securely exported to 'portfolio_summary.txt'.")
    except IOError:
        print("\n⚠️ Note: Could not write statement file to disk.")

if __name__ == "__main__":
    run_portfolio_tracker()