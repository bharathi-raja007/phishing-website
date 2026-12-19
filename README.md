# AI-Based Phishing Website Detection System
PhishGuard AI • MCA project • Bharathi Raja K

## Windows setup
ZIP-ஐ Extract All செய்யவும். Python 3.10+ தேவை. START_WINDOWS.bat-ஐ double-click செய்யவும். முதல் முறை Flask install ஆக internet தேவை. Terminal திறந்திருக்கும்போது browser-ல் http://127.0.0.1:5000 திறக்கவும். நிறுத்த Ctrl+C அழுத்தவும்.

Alternatively open the extracted project folder in VS Code. Run in PowerShell from the folder containing app.py.

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe app.py

If Windows recognizes only py, replace the first python with py. No activation, database, scikit-learn or API key required. On Linux/macOS use python3 and .venv/bin/python.

## Review demo
1. Click example.org for a likely legitimate prediction.
2. Click the second example for a likely phishing prediction. Both examples use reserved domains. No website is contacted.
3. Show the host and extracted features. Expand Model performance to explain the confusion matrix.
4. Try http://example.org to demonstrate that an HTTP warning is independent of the model.

## How it works
The HTML form sends a POST request to app.py. features.py validates the address, extracts the hostname and computes 12 yes/no indicators. For example, verify-account-382.example.test has a hyphen, multiple digits and an account term. These clues can occur on legitimate websites too.

train.py counts how often each feature appears in each class. It estimates P(feature present | class) as (present count + 1) / (class count + 2). This smoothing avoids zero probabilities. prediction.py adds the log class prior and the log probabilities of present and absent features. The higher score determines the class. Naïve Bayes assumes conditional independence. Some features overlap, so the UI avoids presenting scores as calibrated probabilities.

சுருக்கமாக, URL-ல் உள்ள hostname-ஐ பிரித்து 12 கேள்விகளுக்கு ஆம் அல்லது இல்லை என்று கணக்கிடுகிறோம். Training data-வில் இந்த அம்சங்கள் எந்த வகையில் அதிகம் வருகின்றன என்பதை வைத்து model கணிக்கிறது. Website-ஐ திறந்து பார்க்காது.

## Reproduce
The trained model.json is included. To retrain from dataset/urls.csv.gz, stop the server, run the commands below and restart it. Run from this directory.

    python train.py
    python -m unittest -v

The compressed CSV contains potentially malicious URLs. Treat them as text only. Never open them. Optional rebuild from the original UCI file with python prepare.py PhiUSIIL_Phishing_URL_Dataset.csv replaces the bundled CSV. Retrain afterward.

## Data and evaluation
Arvind Prasad and Shalini Chandra (2024), PhiUSIIL Phishing URL (Website), UCI Machine Learning Repository, https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+website . Dataset distributed under CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ . Changes include retaining URL and label, mapping source 0 to phishing and 1 to legitimate, filtering invalid inputs, excluding conflicting labels and deduplicating exact URLs. 235,366 of 235,795 rows remain. Internal model class 1 means phishing.

A deterministic split groups normalized hostnames using CRC32 modulo 5. Bucket 0 is held out. Training uses 188,383 URLs. Testing uses 46,983. Phishing is the positive class. True positives 11,306, false negatives 8,649, true negatives 24,750, false positives 2,278. Accuracy 76.74%, precision 83.23%, recall 56.66%, F1 67.42%.

## Limits
All original legitimate rows used HTTPS, www and a root or empty path. To reduce this bias the classifier excludes scheme, leading www, path and query. Related subdomains can cross the split. Different paths on the same hostname receive the same prediction. No live reputation, redirect, certificate or page checks are performed. The dataset is historical. Evaluate on fresh independently labeled data before considering practical use. Never rely on a prediction to authorize payment or login. Keep the Flask development server local.
