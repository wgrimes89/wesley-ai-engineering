# prmpt3d – AI Art Commission Workflow

This project models the workflow for your AI art brand, prmpt3d.

Flow:
1. Client submits a form with preferences and reference images.
2. System summarizes requirements and proposes 2–3 prompt directions.
3. Draft images are generated (externally via MidJourney, etc.).
4. Client reviews and sends feedback.
5. System tracks revisions and final delivery notes.

## Files

- `prmpt3d_workflow.py` – Models the state machine / steps in the workflow.
- `prompts.md` – Space for structured prompts used at each stage.
