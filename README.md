# Health Screening Agent

An AI agent (Anthropic API + tool use) that helps interpret symptoms and common medical numbers.

> **Disclaimer:** Educational tool only. It does not diagnose disease or replace a doctor. In an emergency, call your local emergency number.

## What it does
| Tool | Purpose |
|---|---|
| `check_red_flags` | Detects emergency warning signs (chest pain, stroke signs...) |
| `symptom_checker` | Matches symptoms to possible conditions (educational) |
| `calculate_bmi` | BMI + WHO category |
| `classify_blood_pressure` | ACC/AHA 2017 hypertension categories |
| `assess_glucose` | Fasting glucose / HbA1c (ADA prediabetes and diabetes ranges) |
| `calculate_egfr` | Kidney function, CKD-EPI 2021 |

Calculations run in plain Python (`agent/calculators.py`), so results are deterministic and testable. The LLM only decides which tool to call and explains the result.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env     # add ANTHROPIC_API_KEY
python main.py
```

## Test calculators (no API key needed)
```bash
python tests/test_calculators.py
```

## Example prompts
- "My BP is 148/94, what does it mean?"
- "Fasting sugar 118 and HbA1c 6.0"
- "I'm 45, female, creatinine 1.3. How are my kidneys?"
- "Fever, chills and body ache for 3 days"

## Extend
Add a function in `agent/calculators.py`, its schema in `agent/tools.py` (`TOOLS` and `TOOL_FUNCTIONS`), and a test. Ideas: cardiovascular risk score, Wells score, CHA2DS2-VASc, ML model for lab-report classification.

## Limits
The symptom knowledge base is small and simplified. Do not use this for clinical decisions.
