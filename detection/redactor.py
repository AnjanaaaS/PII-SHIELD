
from detection.pii_detector import detect_pii


def redact_text(text):

    detections = detect_pii(text)

    sanitized_text = text

    # Replace from right to left
    for item in reversed(detections):

        start = item["start"]
        end = item["end"]
        pii_type = item["type"]

        replacement = f"[{pii_type.upper()} REDACTED]"

        sanitized_text = (
            sanitized_text[:start]
            + replacement
            + sanitized_text[end:]
        )

    return sanitized_text, detections
