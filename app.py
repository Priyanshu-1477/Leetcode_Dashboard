import pandas as pd
import streamlit as st

from data_manager import (
    get_available_companies,
    add_manual_company_if_missing,
    load_selected_companies,
    normalize_company_name,
    detect_question_column,
    list_company_csvs,
)
from progress_store import (
    load_progress,
    save_progress,
    get_question_progress,
    update_question_progress,
)

st.set_page_config(page_title="LeetCode Company Dashboard", layout="wide")

st.title("LeetCode Company Dashboard")
st.caption("Track company-wise questions, attempts, notes, revisions, and progress.")

progress = load_progress()

# ----------------------------
# Sidebar: company selection
# ----------------------------
st.sidebar.header("Company Selection")

available_companies = get_available_companies()

# st.sidebar.subheader("Available companies from data folder")
# if available_companies:
#     st.sidebar.write(", ".join(available_companies))
# else:
#     st.sidebar.info("No company folders found in the data directory yet.")

selected_from_list = st.sidebar.multiselect(
    "Select companies from listed folders",
    options=available_companies,
    default=[]
)

st.sidebar.subheader("Add companies manually")
manual_company_input = st.sidebar.text_input(
    "Type company names separated by commas",
    placeholder="Google, Amazon, Uber"
)

if st.sidebar.button("Add manual companies"):
    manual_names = [normalize_company_name(x) for x in manual_company_input.split(",") if x.strip()]
    if not manual_names:
        st.sidebar.warning("Please enter at least one company name.")
    else:
        created = []
        for company in manual_names:
            ok, msg = add_manual_company_if_missing(company)
            if ok:
                created.append(company)
        st.sidebar.success(f"Added or ensured folders for: {', '.join(created)}")
        st.rerun()

manual_selected = [normalize_company_name(x) for x in manual_company_input.split(",") if x.strip()]

final_selected_companies = sorted(set(selected_from_list + manual_selected))

st.sidebar.markdown("---")
st.sidebar.write("### Final selected companies")
if final_selected_companies:
    st.sidebar.write(", ".join(final_selected_companies))
else:
    st.sidebar.write("No companies selected.")

# ----------------------------
# Main data loading
# ----------------------------
if not final_selected_companies:
    st.info("Select companies from the sidebar or add them manually to begin.")
    st.stop()

df = load_selected_companies(final_selected_companies, progress)

if df.empty:
    st.warning("No CSV data found for the selected companies.")
    st.stop()

question_col = detect_question_column(df)

# ----------------------------
# Filters
# ----------------------------
st.subheader("Filters")

filter_col1, filter_col2, filter_col3, filter_col4 = st.columns(4)

with filter_col1:
    company_filter = st.multiselect(
        "Company",
        options=sorted(df["Company"].dropna().astype(str).unique().tolist()),
        default=sorted(df["Company"].dropna().astype(str).unique().tolist())
    )

with filter_col2:
    status_options = sorted(df["Status"].dropna().astype(str).unique().tolist())
    status_filter = st.multiselect(
        "Status",
        options=status_options,
        default=status_options
    )

with filter_col3:
    confidence_options = sorted(df["Confidence"].dropna().astype(str).unique().tolist())
    confidence_filter = st.multiselect(
        "Confidence",
        options=confidence_options,
        default=confidence_options
    )

with filter_col4:
    priority_options = sorted(df["Priority"].dropna().astype(str).unique().tolist())
    priority_filter = st.multiselect(
        "Priority",
        options=priority_options,
        default=priority_options
    )

difficulty_col = None
for possible in ["Difficulty", "Level"]:
    if possible in df.columns:
        difficulty_col = possible
        break

filter_col5, filter_col6 = st.columns(2)

with filter_col5:
    if difficulty_col:
        difficulty_options = sorted(df[difficulty_col].dropna().astype(str).unique().tolist())
        difficulty_filter = st.multiselect(
            "Difficulty",
            options=difficulty_options,
            default=difficulty_options
        )
    else:
        difficulty_filter = []

with filter_col6:
    max_attempts = int(df["Attempts"].fillna(0).max()) if not df.empty else 0
    attempts_limit = st.slider("Max attempts", 0, max(10, max_attempts), max(10, max_attempts))

filtered_df = df.copy()
filtered_df = filtered_df[filtered_df["Company"].isin(company_filter)]
filtered_df = filtered_df[filtered_df["Status"].isin(status_filter)]
filtered_df = filtered_df[filtered_df["Confidence"].isin(confidence_filter)]
filtered_df = filtered_df[filtered_df["Priority"].isin(priority_filter)]
filtered_df = filtered_df[filtered_df["Attempts"].fillna(0).astype(int) <= attempts_limit]

if difficulty_col:
    filtered_df = filtered_df[filtered_df[difficulty_col].isin(difficulty_filter)]

# ----------------------------
# Summary metrics
# ----------------------------
st.subheader("Overview")

m1, m2, m3, m4 = st.columns(4)

total_questions = len(filtered_df)
done_count = int((filtered_df["Status"] == "Done").sum())
in_progress_count = int((filtered_df["Status"] == "In Progress").sum())
not_done_count = int((filtered_df["Status"] == "Not Done").sum())

with m1:
    st.metric("Total Questions", total_questions)

with m2:
    st.metric("Done", done_count)

with m3:
    st.metric("In Progress", in_progress_count)

with m4:
    st.metric("Not Done", not_done_count)

# ----------------------------
# Data table
# ----------------------------
st.subheader("Question Table")
st.dataframe(filtered_df, use_container_width=True)

# ----------------------------
# Edit section
# ----------------------------
st.subheader("Update a Question")

if filtered_df.empty:
    st.info("No rows available after filtering.")
    st.stop()

# ✅ UPDATED DISPLAY (includes UniqueID + Source File)
display_columns = ["Company", question_col, "Source File", "UniqueID"]

display_df = filtered_df[display_columns].copy()
display_df["Display"] = (
    display_df["Company"] + " | " +
    display_df[question_col].astype(str) + " | " +
    display_df["Source File"]
)

selected_display = st.selectbox(
    "Choose a question",
    options=display_df["Display"].tolist()
)

selected_row = display_df[display_df["Display"] == selected_display].iloc[0]

# ✅ Use UniqueID
unique_id = selected_row["UniqueID"]

existing = get_question_progress(progress, unique_id)

edit_col1, edit_col2, edit_col3 = st.columns(3)

with edit_col1:
    status_value = st.selectbox(
        "Status",
        options=["Not Done", "In Progress", "Done"],
        index=["Not Done", "In Progress", "Done"].index(existing.get("Status", "Not Done"))
        if existing.get("Status", "Not Done") in ["Not Done", "In Progress", "Done"] else 0
    )

    attempts_value = st.number_input(
        "Attempts",
        min_value=0,
        value=int(existing.get("Attempts", 0)),
        step=1
    )

    revision_value = st.number_input(
        "Revision Count",
        min_value=0,
        value=int(existing.get("Revision Count", 0)),
        step=1
    )

with edit_col2:
    confidence_value = st.selectbox(
        "Confidence",
        options=["Low", "Medium", "High"],
        index=["Low", "Medium", "High"].index(existing.get("Confidence", "Low"))
        if existing.get("Confidence", "Low") in ["Low", "Medium", "High"] else 0
    )

    priority_value = st.selectbox(
        "Priority",
        options=["Low", "Medium", "High"],
        index=["Low", "Medium", "High"].index(existing.get("Priority", "Medium"))
        if existing.get("Priority", "Medium") in ["Low", "Medium", "High"] else 1
    )

    time_taken_value = st.number_input(
        "Time Taken (min)",
        min_value=0,
        value=int(existing.get("Time Taken (min)", 0)),
        step=1
    )

with edit_col3:
    last_attempted_value = st.text_input(
        "Last Attempted",
        value=str(existing.get("Last Attempted", "")),
        placeholder="YYYY-MM-DD"
    )

    pattern_value = st.text_input(
        "Pattern / Topic",
        value=str(existing.get("Pattern", "")),
        placeholder="e.g. DP, Graph, Sliding Window"
    )

notes_value = st.text_area(
    "Notes",
    value=str(existing.get("Notes", "")),
    height=140
)

save_col1, save_col2 = st.columns(2)

with save_col1:
    if st.button("Save Progress", use_container_width=True):
        updates = {
            "Status": status_value,
            "Attempts": int(attempts_value),
            "Revision Count": int(revision_value),
            "Confidence": confidence_value,
            "Priority": priority_value,
            "Time Taken (min)": int(time_taken_value),
            "Last Attempted": last_attempted_value,
            "Pattern": pattern_value,
            "Notes": notes_value,
        }

        progress = update_question_progress(
            progress=progress,
            unique_id=unique_id,
            updates=updates
        )
        save_progress(progress)
        st.success(f"Saved progress!")
        st.rerun()

with save_col2:
    if st.button("Mark Done + Add 1 Attempt", use_container_width=True):
        current_attempts = int(existing.get("Attempts", 0))
        current_revisions = int(existing.get("Revision Count", 0))

        updates = {
            "Status": "Done",
            "Attempts": current_attempts + 1,
            "Revision Count": current_revisions,
            "Confidence": existing.get("Confidence", "Medium"),
            "Priority": existing.get("Priority", "Medium"),
            "Time Taken (min)": int(existing.get("Time Taken (min)", 0)),
            "Last Attempted": existing.get("Last Attempted", ""),
            "Pattern": existing.get("Pattern", ""),
            "Notes": existing.get("Notes", ""),
        }

        progress = update_question_progress(
            progress=progress,
            unique_id=unique_id,
            updates=updates
        )
        save_progress(progress)
        st.success(f"Marked done!")
        st.rerun()

# 🔥 NEW FEATURE
if st.button("🔥 Mark ALL occurrences of this question"):
    question_value = selected_row[question_col]

    matches = df[df[question_col] == question_value]

    for _, r in matches.iterrows():
        uid = r["UniqueID"]
        progress = update_question_progress(
            progress,
            uid,
            {"Status": "Done"}
        )

    save_progress(progress)
    st.success("All duplicate questions marked Done!")
    st.rerun()

# ----------------------------
# Company folder overview
# ----------------------------
st.subheader("Company Folder Overview")

overview_rows = []
for company in final_selected_companies:
    csvs = list_company_csvs(company)
    overview_rows.append({
        "Company": company,
        "CSV Files Found": len(csvs),
        "Files": ", ".join(csvs) if csvs else "No CSV files yet"
    })

overview_df = pd.DataFrame(overview_rows)
st.dataframe(overview_df, use_container_width=True)