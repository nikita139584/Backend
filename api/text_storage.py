import json
from uuid import uuid4

from django.conf import settings
from django.utils import timezone


def save_text_submission(text):
    """Append a text submission to the server-side JSON file."""
    storage_path = settings.BASE_DIR / "data" / "submitted_texts.json"
    storage_path.parent.mkdir(parents=True, exist_ok=True)

    if storage_path.exists():
        with storage_path.open("r", encoding="utf-8") as json_file:
            submissions = json.load(json_file)
        if not isinstance(submissions, list):
            raise ValueError("The JSON storage file must contain a list.")
    else:
        submissions = []

    submission = {
        "id": str(uuid4()),
        "text": text,
        "created_at": timezone.now().isoformat(),
    }
    submissions.append(submission)

    temporary_path = storage_path.with_suffix(".json.tmp")
    with temporary_path.open("w", encoding="utf-8") as json_file:
        json.dump(submissions, json_file, ensure_ascii=False, indent=2)
        json_file.write("\n")
    temporary_path.replace(storage_path)

    return submission
