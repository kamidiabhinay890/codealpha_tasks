# stock_portfolio_tracker.py
import csv
from datetime import datetime

# Hardcoded stock prices (example)
STOCK_PRICES = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOGL": 2800.0,
    "MSFT": 300.0,
    "AMZN": 3300.0,
    "NFLX": 400.0
}

def get_positive_float(prompt):
    while True:
        s = input(prompt).strip()
        try:
            val = float(s)
            if val < 0:
                print("Please enter a non-negative number.")
                continue
            return val
        except ValueError:
            print("Invalid number. Try again.")

def collect_portfolio():
    portfolio = {}  # ticker -> quantity (float)
    print("Enter your stocks (leave ticker blank to finish).")
    while True:
        ticker = input("Ticker (e.g. AAPL): ").strip().upper()
        if ticker == "":
            break
        qty = get_positive_float("Quantity (can be fractional, e.g. 1.5): ")
        if qty == 0:
            print("Zero quantity ignored.")
            continue
        if ticker in portfolio:
            portfolio[ticker] += qty
        else:
            portfolio[ticker] = qty
    return portfolio

def get_price_for_ticker(ticker):
    if ticker in STOCK_PRICES:
        return STOCK_PRICES[ticker]
    # ask user for a price if ticker unknown
    print(f"Price for {ticker} not found in hardcoded list.")
    price = get_positive_float(f"Enter current price for {ticker}: ")
    # optionally add it to the dictionary for this run
    STOCK_PRICES[ticker] = price
    return price

def calculate_values(portfolio):
    details = []  # list of dicts: ticker, qty, price, value
    total = 0.0
    for ticker, qty in portfolio.items():
        price = get_price_for_ticker(ticker)
        value = qty * price
        details.append({"ticker": ticker, "quantity": qty, "price": price, "value": value})
        total += value
    return details, total

def print_report(details, total):
    print("\nPortfolio Report")
    print("-" * 40)
    print(f"{'Ticker':<8} {'Qty':>8} {'Price':>12} {'Value':>12}")
    print("-" * 40)
    for d in details:
        print(f"{d['ticker']:<8} {d['quantity']:>8.4g} {d['price']:>12.2f} {d['value']:>12.2f}")
    print("-" * 40)
    print(f"{'Total Investment':<28} {total:>12.2f}\n")

def save_txt(details, total, filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Portfolio Report\n")
        f.write("-" * 40 + "\n")
        f.write(f"{'Ticker':<8} {'Qty':>8} {'Price':>12} {'Value':>12}\n")
        f.write("-" * 40 + "\n")
        for d in details:
            f.write(f"{d['ticker']:<8} {d['quantity']:>8.4g} {d['price']:>12.2f} {d['value']:>12.2f}\n")
        f.write("-" * 40 + "\n")
        f.write(f"{'Total Investment':<28} {total:>12.2f}\n")

def save_csv(details, total, filename):
    with open(filename, "w", newline='', encoding="utf-8") as csvfile:
        fieldnames = ["ticker", "quantity", "price", "value"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for d in details:
            writer.writerow({
                "ticker": d["ticker"],
                "quantity": d["quantity"],
                "price": f"{d['price']:.2f}",
                "value": f"{d['value']:.2f}"
            })
        # write total as a trailing row
        writer.writerow({"ticker": "TOTAL", "quantity": "", "price": "", "value": f"{total:.2f}"})

def main():
    print("=== Simple Stock Portfolio Tracker ===")
    portfolio = collect_portfolio()
    if not portfolio:
        print("No stocks entered. Exiting.")
        return

    details, total = calculate_values(portfolio)
    print_report(details, total)

    # offer save options
    save_choice = input("Save results? (n = no, t = .txt, c = .csv, b = both) [n]: ").strip().lower()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    if save_choice == "t":
        txt_name = f"portfolio_{timestamp}.txt"
        save_txt(details, total, txt_name)
        print(f"Saved report to {txt_name}")
    elif save_choice == "c":
        csv_name = f"portfolio_{timestamp}.csv"
        save_csv(details, total, csv_name)
        print(f"Saved CSV to {csv_name}")
    elif save_choice == "b":
        txt_name = f"portfolio_{timestamp}.txt"
        csv_name = f"portfolio_{timestamp}.csv"
        save_txt(details, total, txt_name)
        save_csv(details, total, csv_name)
        print(f"Saved report to {txt_name} and {csv_name}")
    else:
        print("Results not saved.")

if __name__ == "__main__":
    main()
