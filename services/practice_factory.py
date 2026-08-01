from services.prompts import (
    QUIZ_PROMPT,
    FLASHCARD_PROMPT,
    TRUE_FALSE_PROMPT,
    FILL_BLANK_PROMPT,
    SUMMARY_PROMPT,
    KEY_CONCEPTS_PROMPT,
    MINDMAP_PROMPT,
    REVISION_NOTES_PROMPT,
)


def get_practice_prompt(activity: str):
    """
    Return the correct prompt for a practice or revision activity.
    """

    prompts = {
        "quiz": QUIZ_PROMPT,
        "flashcards": FLASHCARD_PROMPT,
        "true_false": TRUE_FALSE_PROMPT,
        "fill_blank": FILL_BLANK_PROMPT,
        "summary": SUMMARY_PROMPT,
        "key_concepts": KEY_CONCEPTS_PROMPT,
        "mindmap": MINDMAP_PROMPT,
        "revision_notes": REVISION_NOTES_PROMPT,
    }

    if activity not in prompts:
        raise ValueError(f"Unknown activity: {activity}")

    return prompts[activity]