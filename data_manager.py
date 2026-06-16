import os
from typing import List, Tuple
import pandas as pd

DATA_DIR = "data"

TRACKING_DEFAULTS = {
    "Status": "Not Done",
    "Attempts": 0,
    "Last Attempted": "",
    "Notes": "",
    "Pattern": "",
    "Revision Count": 0,
    "Confidence": "Low",
    "Time Taken (min)": 0,
    "Priority": "Medium",
    "Source File": "",
    "Company": "",
}


def ensure_data_dir() -> None:
    os.makedirs(DATA_DIR, exist_ok=True)


def get_available_companies() -> List[str]:
    ensure_data_dir()
    companies = []

    for item in os.listdir(DATA_DIR):
        full_path = os.path.join(DATA_DIR, item)
        if os.path.isdir(full_path):
            companies.append(item)

    return sorted(companies)


def normalize_company_name(name: str) -> str:
    return " ".join(name.strip().split())


def ensure_company_folder(company: str) -> str:
    ensure_data_dir()
    company = normalize_company_name(company)
    company_path = os.path.join(DATA_DIR, company)
    os.makedirs(company_path, exist_ok=True)
    return company_path


def list_company_csvs(company: str) -> List[str]:
    company_path = os.path.join(DATA_DIR, company)
    if not os.path.isdir(company_path):
        return []

    files = [
        f for f in os.listdir(company_path)
        if f.lower().endswith(".csv")
    ]
    return sorted(files)


def detect_question_column(df: pd.DataFrame) -> str:
    possible_names = ["Question", "Title", "Problem", "Problem Name", "Question Title"]
    for col in possible_names:
        if col in df.columns:
            return col

    return df.columns[0]


def enhance_dataframe(df: pd.DataFrame, company: str, source_file: str) -> pd.DataFrame:
    df = df.copy()

    question_col = detect_question_column(df)

    for col, default_value in TRACKING_DEFAULTS.items():
        if col not in df.columns:
            df[col] = default_value

    df["Company"] = company
    df["Source File"] = source_file

    # 🔥 UNIQUE ID (MAIN FIX)
    df["UniqueID"] = (
        df["Company"].astype(str) + "||" +
        df["Source File"].astype(str) + "||" +
        df[question_col].astype(str)
    )

    return df


def load_company_data(company: str) -> pd.DataFrame:
    csv_files = list_company_csvs(company)
    if not csv_files:
        return pd.DataFrame()

    all_dfs = []

    for file_name in csv_files:
        file_path = os.path.join(DATA_DIR, company, file_name)
        try:
            df = pd.read_csv(file_path)
            df = enhance_dataframe(df, company, file_name)
            all_dfs.append(df)
        except Exception:
            continue

    if not all_dfs:
        return pd.DataFrame()

    combined = pd.concat(all_dfs, ignore_index=True)
    return combined


# 🔥 UPDATED: now uses UniqueID instead of (company + question)
def merge_progress_into_dataframe(df: pd.DataFrame, progress: dict) -> pd.DataFrame:
    if df.empty:
        return df

    df = df.copy()

    for idx, row in df.iterrows():
        uid = row.get("UniqueID")

        if uid in progress:
            for track_col, value in progress[uid].items():
                df.at[idx, track_col] = value

    return df


def load_selected_companies(companies: List[str], progress: dict) -> pd.DataFrame:
    frames = []

    for company in companies:
        company = normalize_company_name(company)
        df = load_company_data(company)

        if not df.empty:
            df = merge_progress_into_dataframe(df, progress)
            frames.append(df)

    if not frames:
        return pd.DataFrame()

    return pd.concat(frames, ignore_index=True)


def add_manual_company_if_missing(company: str) -> Tuple[bool, str]:
    company = normalize_company_name(company)

    if not company:
        return False, "Company name is empty."

    ensure_company_folder(company)
    return True, f"Company folder created or already exists: {company}"