import csv
import os
from datetime import datetime

FEEDBACK_FILE = "logs/feedback.csv"


def log_feedback(
    question,
    answer,
    feedback,
):
    """
    Save user feedback for future evaluation.
    """

    os.makedirs("logs", exist_ok=True)

    file_exists = os.path.exists(FEEDBACK_FILE)

    with open(
        FEEDBACK_FILE,
        "a",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "Question",
                "Answer",
                "Feedback",
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            question,
            answer,
            feedback,
        ])