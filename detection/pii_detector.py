
import re

def detect_email(text):

    pattern = r'[\w.-]+@[\w.-]+\.\w+'

    matches = re.findall(pattern, text)

    return matches


# Test our function
sample = "Contact me at rahul@gmail.com"

result = detect_email(sample)


def detect_phone(text):

    pattern = r'(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)'

    matches = re.findall(pattern, text)

    return matches
sample_phone = "Call me at 9876543210"

result = detect_phone(sample_phone)


def detect_pan(text):

    pattern = r'\b[A-Z]{5}[0-9]{4}[A-Z]\b'

    matches = re.findall(pattern, text)

    return matches
sample_pan = "My PAN number is ABCDE1234F"

result = detect_pan(sample_pan)


def detect_aadhaar(text):

    pattern = r'(?<!\d)(?:\d{4}[\s-]?){2}\d{4}(?!\d)'

    matches = re.findall(pattern, text)

    return matches
sample_aadhaar = "Aadhaar: 1234 5678 9012"

result = detect_aadhaar(sample_aadhaar)


def detect_password(text):

    pattern = r'(?i)\b(password|passwd)\s*[:=]\s*([^\s,;]+)'

    matches = re.findall(pattern, text)

    return [match[1] for match in matches]


def detect_api_key(text):

    patterns = [
        # Label-based API keys and tokens
        r'(?i)\b(?:api[\s_-]?key|access[\s_-]?token|secret[\s_-]?key)\s*[:=]\s*([^\s,;]+)',

        # GitHub personal access tokens
        r'\bgh[pousr]_[A-Za-z0-9]{20,}\b',

        # Google API keys
        r'\bAIza[0-9A-Za-z_-]{35}\b',

        # Stripe-style secret keys
        r'\bsk_(?:live|test)_[0-9a-zA-Z]{10,}\b'
    ]

    detected = []

    for pattern in patterns:
        matches = re.findall(pattern, text)

        detected.extend(matches)

    return detected


def detect_pii(text):

    results = []

    detectors = [
        ("email", detect_email),
        ("phone", detect_phone),
        ("pan", detect_pan),
        ("aadhaar", detect_aadhaar),
        ("password", detect_password),
        ("api_key", detect_api_key)
    ]

    for pii_type, detector in detectors:

        detected_values = detector(text)

        for value in detected_values:

            # Find every occurrence without exposing its value
            for match in re.finditer(re.escape(value), text):

                results.append({
                    "type": pii_type,
                    "start": match.start(),
                    "end": match.end()
                })

    # Remove duplicate detections at identical positions
    unique_results = {}

    for item in results:
        key = (item["start"], item["end"])

        if key not in unique_results:
            unique_results[key] = item

    results = list(unique_results.values())

    results.sort(key=lambda x: x["start"])

    return results
