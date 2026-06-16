# LeetCode Company Dashboard

A powerful Streamlit-based dashboard for managing and tracking company-specific coding interview preparation. The platform helps users organize LeetCode questions by company, monitor progress, track revisions, analyze preparation statistics, and maintain structured interview readiness across multiple organizations.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Status](https://img.shields.io/badge/Status-Active-success)

---

## 🚀 Overview

LeetCode Company Dashboard transforms scattered interview preparation into a structured workflow.

Instead of maintaining spreadsheets, notes, or multiple trackers, this dashboard centralizes:

- Company-wise interview questions
- Question completion tracking
- Revision management
- Confidence assessment
- Priority planning
- Attempt history
- Topic categorization
- Preparation analytics

The application is designed for students, software engineers, and interview candidates preparing for placements, internships, and job switches.

---

## ✨ Features

### 🏢 Multi-Company Question Management

- Select one or multiple companies
- Add companies manually
- Load company-specific question datasets
- Track preparation across different organizations

### 📋 Question Tracking System

For every question, track:

- Status (Done / In Progress / Not Done)
- Number of attempts
- Revision count
- Confidence level
- Priority level
- Last attempted date
- Time spent solving
- Notes and observations
- Pattern / Topic information

### 📊 Interactive Dashboard

View preparation insights such as:

- Total Questions
- Questions Completed
- Questions In Progress
- Questions Pending

Get an instant overview of your interview readiness.

### 🔍 Advanced Filtering

Filter questions by:

- Company
- Difficulty
- Status
- Confidence
- Priority
- Maximum Attempts

This enables focused preparation sessions and targeted revision.

### 📚 Rich Question Metadata

Each question contains:

- Title
- Difficulty
- Acceptance Rate
- LeetCode Link
- Frequency Score
- Topics
- Source File
- Company Name
- Unique Identifier

### 🔄 Revision Tracking

Maintain a structured revision process:

- Track revision count
- Mark questions for future review
- Monitor weak areas
- Improve long-term retention

### 📝 Notes & Learning Journal

Store personal insights:

- Key observations
- Mistakes made
- Optimal approaches
- Revision notes
- Interview tips

### 📂 Company Folder Analysis

Automatically displays:

- Available company folders
- Number of CSV files
- Dataset structure
- Question sources

### ⚡ Quick Actions

- Save Progress
- Mark Question Done
- Increment Attempts Automatically
- Bulk Mark Question Occurrences

---

## 🖼️ Dashboard Screenshots

### Main Dashboard

Features advanced filtering, company selection, and preparation analytics.

### Question Management

Update:

- Status
- Confidence
- Attempts
- Revision Count
- Time Taken
- Priority
- Notes

all from a single interface.

### Company Analytics

Displays:

- Available company datasets
- Question sources
- File organization
- Preparation coverage

---

## 🛠️ Tech Stack

### Frontend

- Streamlit

### Backend Logic

- Python

### Data Processing

- Pandas

### Data Storage

- JSON
- CSV

### Visualization

- Streamlit Components
- Interactive Data Tables

---

## 📂 Project Structure

```text
.
├── app.py
├── data_manager.py
├── progress.json
├── progress_store.py
├── requirements.txt
└── __pycache__
    ├── data_manager.cpython-310.pyc
    └── progress_store.cpython-310.pyc
```

### File Responsibilities

| File | Description |
|--------|------------|
| `app.py` | Main Streamlit dashboard application |
| `data_manager.py` | Loads, processes, and manages company question datasets |
| `progress_store.py` | Handles persistence of user progress |
| `progress.json` | Stores dashboard progress data |
| `requirements.txt` | Project dependencies |

---

## 📈 Tracked Metrics

The dashboard maintains:

- Question Status
- Attempts
- Confidence Level
- Priority
- Revision Count
- Time Taken
- Notes
- Topics
- Last Attempt Date
- Completion Progress

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Priyanshu-1477/leetcode-company-dashboard.git
cd leetcode-company-dashboard
```

### Create Virtual Environment

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Locally

Launch the Streamlit application:

```bash
streamlit run app.py
```

The dashboard will be available at:

```text
http://localhost:8501
```

---

## 🎯 Example Workflow

1. Select one or more target companies.
2. Browse available interview questions.
3. Filter questions by difficulty or status.
4. Attempt a question.
5. Record notes and observations.
6. Update confidence level.
7. Save progress.
8. Track revisions over time.
9. Monitor overall interview readiness.

---

## 💡 Use Cases

### Students

- Placement preparation
- Internship preparation
- DSA roadmap tracking

### Software Engineers

- Job switch preparation
- Company-specific interview preparation
- Revision management

### Competitive Programmers

- Problem tracking
- Topic-wise analysis
- Structured revision workflow

---

## 🔮 Future Improvements

- User Authentication
- Cloud Sync
- PostgreSQL Support
- Team Collaboration
- Interview Calendar
- Spaced Repetition Scheduling
- Progress Heatmaps
- Company Trend Analytics
- LeetCode API Integration
- AI-Based Question Recommendations

---

## 🤝 Contributing

Contributions are welcome.

```bash
# Fork repository

# Create branch
git checkout -b feature-name

# Commit changes
git commit -m "Add new feature"

# Push changes
git push origin feature-name
```

Open a Pull Request with a detailed description of your changes.

---

## 📜 License

MIT License

---

## 👨‍💻 Author

**Priyanshu Raj**

GitHub: https://github.com/Priyanshu-1477

---

### Track. Revise. Analyze. Crack Interviews. 🚀
