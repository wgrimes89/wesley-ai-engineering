# AI News Aggregation Agent

This project implements a daily AI news research agent that:

- Pulls AI-related news from multiple sources (APIs, RSS, etc.).
- Summarizes the last 24 hours.
- Generates 2–3 TikTok-ready talking points or script outlines.
- Outputs both a human-readable summary and a structured JSON object.

## Files

- `news_agent.py` – Main entry point for the script.
- `prompts.md` – Place to store and iterate on your best system & user prompts.

## Getting Started

1. Ensure you have created a `.env` file based on `env.example` in the repo root.
2. Install dependencies:

   ```bash
   pip install -r ../requirements.txt
   ```

3. Run the script:

   ```bash
   python news_agent.py
   ```

4. Extend with scheduling (cron, GitHub Actions, or external tooling) once stable.
