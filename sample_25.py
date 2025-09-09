import pandas as pd
import google.generativeai as genai

# Configure Gemini API key
genai.configure(api_key="AIzaSyDp9VryexgRb93yrEwI6UDRU0QVdOZZ-34")  # Replace with your actual key

# Load dataset
file_path = "CaseStudy_Quality_sample25.xlsx"
df = pd.read_excel(file_path)

# Take a sample of 5 rows
sample_data = df.sample(5).to_dict(orient="records")

# Prepare prompt
prompt = f"""
You are a data quality assistant. 
The dataset has the following fields: 
[timevalue, companynameofficial, fiscalperiodend, operationstatustype, ipostatustype, geonameen, industrycode, REVENUE, unit_REVENUE].

Check the following records for inconsistencies or anomalies, such as:
- Fiscal period end not matching the year in timevalue
- Invalid operation/ipostatustype values
- Revenue that is zero, negative, or unrealistic
- Currency mismatch with country

Data sample:
{sample_data}

List all issues you can detect with reasoning, in JSON format:
[{{"row_index": , "issue": "", "reason": ""}}, ...]
"""

# Call Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")  # Free, fast model
response = model.generate_content(prompt)

# Print output
print(response.text)
