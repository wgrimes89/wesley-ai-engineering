"""trading_agent.py

SPY options trading analysis agent (paper trading demo).

Flow:
1. Receive a market event (e.g., from TradingView webhook).
2. Parse key details (price, level, pattern).
3. Ask an LLM to generate reasoning and a proposed trade idea.
4. Print an "approve / reject" style decision suggestion.
5. Log the outcome.

This is built for demonstration, not live trading.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Any
import json
import pathlib


@dataclass
class MarketEvent:
    symbol: str
    price: float
    note: str | None = None


def load_sample_event() -> MarketEvent:
    """Load a sample TradingView-style webhook payload."""
    payload_path = pathlib.Path(__file__).parent / "sample_webhook_payload.json"
    if payload_path.exists():
        data = json.loads(payload_path.read_text())
        return MarketEvent(
            symbol=data.get("symbol", "SPY"),
            price=float(data.get("price", 0)),
            note=data.get("note"),
        )
    # Fallback dummy event
    return MarketEvent(symbol="SPY", price=480.0, note="Breakout above intraday level")


def reason_about_event(event: MarketEvent) -> str:
    """Return a placeholder explanation for the trade idea.

    Later, plug this into an LLM call with a well-structured prompt.
    """
    return (
        f"Event received for {event.symbol} at price {event.price}.\n"
        f"Note: {event.note or 'no extra note provided'}.\n\n"
        "Placeholder reasoning: SPY is breaking a key level. Consider a call option if "
        "overall trend, volume, and risk parameters are aligned with your plan."
    )


def main() -> None:
    event = load_sample_event()
    explanation = reason_about_event(event)

    print("=== TRADING EVENT ===")
    print(event)
    print("\n=== AGENT EXPLANATION (DRAFT) ===\n")
    print(explanation)
    print("\nSuggested action: [APPROVE] [REJECT] (manual choice for now)\n")


if __name__ == "__main__":
    main()
