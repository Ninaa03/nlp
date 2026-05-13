import json
import re

# ==========================================
# CLEAN RAW MODEL OUTPUT
# ==========================================

def clean_json_response(raw_text):

    clean_text = re.sub(
        r"```json|```",
        "",
        raw_text
    ).strip()

    return clean_text

# ==========================================
# PARSE JSON
# ==========================================

def parse_json(clean_text):

    try:

        parsed = json.loads(clean_text)

        return parsed

    except Exception as e:

        return {
            "error": "Invalid JSON",
            "details": str(e),
            "raw": clean_text
        }