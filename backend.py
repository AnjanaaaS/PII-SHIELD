from detection.redactor import redact_text


def process_input(text):

    try:
        sanitized_text, detections = redact_text(text)

        return {
            "success": True,
            "sanitized_text": sanitized_text,
            "detections": detections,
            "total_detections": len(detections)
        }

    except Exception as error:

        return {
            "success": False,
            "error": str(error),
            "sanitized_text": None,
            "detections": [],
            "total_detections": 0
        }