# SPY Options Trading Analysis Agent (Paper Trading)

This project hosts a decision-support agent for SPY options trading.

The agent:
- Listens for TradingView webhooks (or reads sample JSON payloads).
- Evaluates price levels, breakouts, or EMA crossovers.
- Generates a natural-language rationale for potential trades.
- Asks for human "approve / reject" decisions.
- Logs trades to the console, CSV, or Google Sheets (future).

> This is **not** live trading code. It is intended for paper trading,
> portfolio demonstration, and reasoning about trade setups.

## Files

- `trading_agent.py` – Core logic and reasoning.
- `sample_webhook_payload.json` – Example TradingView-style payload.
- `prompts.md` – Place to store/refine the agent's system and user prompts.
