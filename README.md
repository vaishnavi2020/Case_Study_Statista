# Company Data Quality Checks – Case Study

## Overview
This project implements a Python-based pipeline to perform **automated plausibility checks** on company data extracted from various sources (e.g., APIs, web scraping). The goal is to detect and flag potential data issues before storing the data in a database or using it for modeling.

The checks include rule-based validations and one **LLM-powered consistency check** using Google's Gemma model via AI Studio.

---

## 🔍 Quality Measures Implemented

1. **Missing Value Detection**  
   Flags rows with any missing fields across key columns.

2. **Revenue Outlier Detection**  
   Uses Z-score method within each company (`providerkey`) to detect unusually high or low revenue values.

3. **Currency Consistency Check**  
   Flags companies with inconsistent `unit_REVENUE` values across different records.

4. **Fiscal Period Format Validation**  
   Identifies malformed or non-date fiscal period entries.

5. **LLM-Assisted Company Name Consistency Check**  
   Uses Google’s Gemma model to detect semantic inconsistencies in company names under the same `providerkey`.

---

## Files

- `CaseStudy_Quality_sample25.xlsx` – Input Excel file containing raw company data.
- `quality_checks.py` – Python script that runs all quality checks and generates output.
- `CaseStudy_Quality_output.xlsx` – Output file with additional columns indicating flagged issues.

---

## How to Run

1. Install dependencies:
   ```bash
   pip install pandas numpy matplotlib seaborn requests google-generativeai