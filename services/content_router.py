from enum import Enum
import re

class ContentType(str, Enum):
    TEXT = "text"
    CODE = "code"
    NUMERIC_EXAMPLE = "numeric_example"
    FORMULA = "formula"
from enum import Enum
import re

class ContentType(str, Enum):
    TEXT = "text"
    CODE = "code"
    NUMERIC_EXAMPLE = "numeric_example"
    FORMULA = "formula"

def detect_content_type(text: str) -> ContentType:
    text_lower = text.lower()

    # ---------- Code ----------
    code_keywords = [
        "public class",
        "public static",
        "void",
        "int[]",
        "arraylist",
        "for(",
        "for (",
        "while(",
        "while (",
        "if(",
        "if (",
        "return",
    ]

    if any(keyword in text_lower for keyword in code_keywords):
        return ContentType.CODE

    # ---------- Numeric Example ----------
    numeric_keywords = [
        "step",
        "iteration",
        "swap",
        "minimum",
        "maximum",
        "smallest",
        "largest",
        "pass",
        "index",
        "sorted",
        "unsorted",
        "selection sort",
        "insertion sort",
        "bubble sort",
    ]

    numbers = re.findall(r"\d+", text)

    has_numeric_keyword = any(
        keyword in text_lower
        for keyword in numeric_keywords
    )

    if len(numbers) >= 4 and has_numeric_keyword:
        return ContentType.NUMERIC_EXAMPLE

    # ---------- Formula ----------
    formula_keywords = [
        "o(",
        "√",
        "∑",
        "%",
        "^",
    ]

    if any(symbol in text for symbol in formula_keywords):
        return ContentType.FORMULA

    # ---------- Default ----------
    return ContentType.TEXT