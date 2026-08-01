from services.content_router import ContentType
from services.prompts import (
    STUDY_PROMPT,
    TUTOR_PROMPT,
    NUMERIC_EXAMPLE_PROMPT,
)


def get_prompt(mode, content_type):
    """
    Select the appropriate Q&A prompt based on mode and detected content type.
    """

    if isinstance(content_type, ContentType):
        content_type = content_type.value

    mode = str(mode).strip().lower()
    content_type = str(content_type).strip().lower()

    # Use the calculation-specific prompt for numerical content
    if content_type == "calculation":
        return NUMERIC_EXAMPLE_PROMPT

    # Code and general content currently use the normal mode prompts
    if mode == "study":
        return STUDY_PROMPT

    if mode == "tutor":
        return TUTOR_PROMPT

    raise ValueError(
        f"Unsupported prompt configuration: "
        f"mode={mode}, content_type={content_type}"
    )