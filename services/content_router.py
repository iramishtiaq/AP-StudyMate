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
    """
    Classify extracted document text as code, numeric example,
    formula, or general text.
    """

    text_lower = text.lower()
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    # --------------------------------------------------
    # Code
    # --------------------------------------------------

    code_keywords = [
        "public class",
        "public static",
        "public int",
        "private ",
        "protected ",
        "void ",
        "int[]",
        "string[]",
        "arraylist",
        "for(",
        "for (",
        "while(",
        "while (",
        "if(",
        "if (",
        "return ",
    ]

    code_symbols = [
        "{",
        "}",
        ";",
        "++",
        "--",
    ]

    code_keyword_matches = sum(
        keyword in text_lower
        for keyword in code_keywords
    )

    code_symbol_matches = sum(
        symbol in text
        for symbol in code_symbols
    )

    if code_keyword_matches >= 1 and code_symbol_matches >= 2:
        return ContentType.CODE

    # --------------------------------------------------
    # Formula
    # --------------------------------------------------

    formula_patterns = [
        # Big-O expressions
        r"\bO\([^)]+\)",

        # Numeric multiplication or division
        r"\d+(?:\.\d+)?\s*[\*/]\s*\d+(?:\.\d+)?",

        # Numeric addition/subtraction only when surrounded by spaces
        # Prevents ranges such as 3-4 and labels such as 4-7-8.
        r"\d+(?:\.\d+)?\s+[\+\-]\s+\d+(?:\.\d+)?",

        # Numeric or symbolic equations
        r"(?:[a-zA-Z]|\d+(?:\.\d+)?)\s*=\s*[^=\n]+",

        # Percentages
        r"\b\d+(?:\.\d+)?\s*%",

        # Mathematical notation
        r"\^",
        r"√",
        r"∑",
    ]

    if any(
        re.search(pattern, text)
        for pattern in formula_patterns
    ):
        return ContentType.FORMULA

    # --------------------------------------------------
    # Numeric worked example
    # --------------------------------------------------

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
        "target",
        "result",
        "low",
        "mid",
        "high",
        "min",
        "max",
        "sorted array",
        "unsorted array",
    ]

    navigation_keywords = [
        "navigate to",
        "lesson",
        "level",
        "unit",
        "page",
        "agenda",
        "table of contents",
    ]

    standalone_number_lines = [
        line
        for line in lines
        if re.fullmatch(r"-?\d+(?:\.\d+)?", line)
    ]

    has_numeric_keyword = any(
        keyword in text_lower
        for keyword in numeric_keywords
    )

    has_navigation_language = any(
        keyword in text_lower
        for keyword in navigation_keywords
    )

    has_algorithm_state = any(
        keyword in text_lower
        for keyword in [
            "low",
            "mid",
            "high",
            "min",
            "max",
            "swap",
            "target",
        ]
    )

    # Strong numeric evidence:
    # multiple values shown as separate lines, as commonly extracted
    # from algorithm diagrams and worked examples.
    has_multiple_values = len(standalone_number_lines) >= 3

    has_two_values = len(standalone_number_lines) >= 2

    if (
        has_numeric_keyword
        and (
            (
                has_multiple_values
                and not has_navigation_language
            )
            or (
                has_two_values
                and has_algorithm_state
            )
        )
    ):
        return ContentType.NUMERIC_EXAMPLE

    # --------------------------------------------------
    # Default
    # --------------------------------------------------

    return ContentType.TEXT