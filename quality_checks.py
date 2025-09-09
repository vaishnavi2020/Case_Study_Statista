import pandas as pd
import numpy as np
import requests

# Load the Excel file
df = pd.read_excel("CaseStudy_Quality_sample25.xlsx")

# -------------------------------
# 1. Missing Value Detection
# -------------------------------
df["missing_flag"] = df.isnull().any(axis=1)

# -------------------------------
# 2. Revenue Outlier Detection
# -------------------------------
df["revenue_outlier_flag"] = False
for key in df["providerkey"].dropna().unique():
    subset = df[df["providerkey"] == key]
    if subset["REVENUE"].notnull().sum() >= 3:
        z_scores = (subset["REVENUE"] - subset["REVENUE"].mean()) / subset["REVENUE"].std()
        df.loc[subset.index, "revenue_outlier_flag"] = np.abs(z_scores) > 2

# -------------------------------
# 3. Currency Consistency Check
# -------------------------------
df["currency_flag"] = df.groupby("providerkey")["unit_REVENUE"].transform(lambda x: x.nunique() > 1)

# -------------------------------
# 4. Fiscal Period Format Validation
# -------------------------------
def validate_fiscal_period(val):
    """Validate the fiscal period format.

    Args:
        val (_type_): _description_

    Returns:
        _type_: _description_
    """
    try:
        pd.to_datetime(val, errors='raise')
        return False
    except:
        return True

df["fiscal_format_flag"] = df["fiscalperiodend"].apply(validate_fiscal_period)

# -------------------------------
# 5. LLM-Assisted Company Name Consistency Check (Gemma via Google AI Studio)
# -------------------------------
API_KEY = "AIzaSyDp9VryexgRb93yrEwI6UDRU0QVdOZZ-34"
GEMMA_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemma-7b:generateContent"

def query_gemma(prompt):
    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.2}
    }
    response = requests.post(f"{GEMMA_URL}?key={API_KEY}", json=payload, headers=headers)
    if response.status_code == 200:
        return response.json()["contents"][0]["parts"][0]["text"]
    else:
        return "Error"

df["llm_name_flag"] = False
for key in df["providerkey"].dropna().unique():
    names = df[df["providerkey"] == key]["companynameofficial"].dropna().unique()
    if len(names) > 1:
        prompt = f"Are these company names consistent or do they contain extraction errors?\n{list(names)}"
        result = query_gemma(prompt)
        if "inconsistent" in result.lower() or "not consistent" in result.lower():
            df.loc[df["providerkey"] == key, "llm_name_flag"] = True

# -------------------------------
# Save the flagged output
# -------------------------------
df.to_excel("CaseStudy_Quality_output.xlsx", index=False)