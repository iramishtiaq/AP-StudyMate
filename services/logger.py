import csv
import os
from datetime import datetime

LOG_FILE = "logs/usage_logs.csv"


def log_request(
    question,
    mode,
    latency,
    prompt_tokens,
    completion_tokens,
    total_tokens,
    estimated_cost,
    confidence,
    guardrail_triggered,
):

    os.makedirs("logs", exist_ok=True)

    file_exists = os.path.exists(LOG_FILE)

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "Question",
                "Mode",
                "Latency (sec)",
                "Prompt Tokens",
                "Completion Tokens",
                "Total Tokens",
                "Estimated Cost ($)",
                "Confidence",
                "Guardrail Triggered"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            question,
            mode,
            round(latency, 2),
            prompt_tokens,
            completion_tokens,
            total_tokens,
            round(estimated_cost, 6),
            confidence,
            guardrail_triggered
        ])