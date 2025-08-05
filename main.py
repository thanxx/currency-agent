import sys
import requests
from transformers import HfAgent, tool

@tool
def convert_uah_to_eur(amount_uah: float) -> float:
    """
    Converts the given amount from UAH to EUR using real-time exchange rate.
    """
    try:
        response = requests.get("https://api.exchangerate.host/latest?base=UAH&symbols=EUR")
        response.raise_for_status()
        rate = response.json()["rates"]["EUR"]
        return round(amount_uah * rate, 2)
    except Exception as e:
        print("Error fetching exchange rate:", e)
        return -1 

def main():
    if len(sys.argv) != 2:
        print("Usage: python convert.py <amount_in_UAH>")
        sys.exit(1)

    try:
        amount_uah = float(sys.argv[1])
    except ValueError:
        print("Please enter a valid number for the amount in UAH.")
        sys.exit(1)

    prompt = f"Convert {amount_uah} UAH to EUR."
    agent = HfAgent("https://api-inference.huggingface.co/models/bigcode/starcoder")
    result = agent.run(prompt, [convert_uah_to_eur])

    if result == -1:
        print("Failed to retrieve exchange rate.")
    else:
        print(f"💱 {amount_uah} UAH is approximately {result} EUR")

if __name__ == "__main__":
    main()
