import json
import os

PROGRESS_FILE = "progress.json"


def load_progress():
    if not os.path.exists(PROGRESS_FILE):
        return {}

    try:
        with open(PROGRESS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}


def save_progress(data):
    with open(PROGRESS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


# ---------------------------------------------------
# ✅ GET PROGRESS
# ---------------------------------------------------
def get_question_progress(progress, unique_id=None, company=None, question=None):
    if unique_id is not None:
        return progress.get(unique_id, {})

    if company and question:
        return progress.get(company, {}).get(question, {})

    return {}


# ---------------------------------------------------
# ✅ UPDATE PROGRESS (FIXED SIGNATURE)
# ---------------------------------------------------
def update_question_progress(progress, unique_id=None, updates=None, company=None, question=None):
    if not isinstance(progress, dict):
        progress = {}

    if updates is None:
        updates = {}

    # ✅ New system
    if unique_id is not None:
        if unique_id not in progress:
            progress[unique_id] = {}

        progress[unique_id].update(updates)

    # ⚠️ Old fallback system
    if company and question:
        if company not in progress:
            progress[company] = {}

        if question not in progress[company]:
            progress[company][question] = {}

        progress[company][question].update(updates)

    return progress