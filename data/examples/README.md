# Example Data Files

This directory contains example data files to help you get started with the Project Roadmap Dashboard.

## Files

### `example_projects.xlsx`
A clean example showing the recommended data format with all optional columns included:
- Project name
- Start Date
- Due Date
- Status
- Owner
- Priority

**Use this as a template** for creating your own project roadmap files.

### `Jira.csv`
Raw Jira export showing how the dashboard handles Jira's default column names:
- `Summary` (mapped to Project)
- `Due date` (mapped to Due Date)
- `Assignee` (mapped to Owner)
- `Status`
- `Priority`

The dashboard automatically detects and remaps Jira columns.

### `Jira_with_dates.csv`
Jira export enhanced with start dates using the `scripts/add_dates_to_jira.py` script.

Shows how to add start dates to Jira exports that only have due dates.

## Quick Tips

1. **Minimum Required**: Only `Project` and `Due Date` columns are required
2. **Jira Exports**: The dashboard auto-detects Jira column names (case-insensitive)
3. **Date Formats**: Supports YYYY-MM-DD, MM/DD/YYYY, and other common formats
4. **Missing Start Dates**: Defaults to 3 months before due date

## Using These Files

1. Open the dashboard: `streamlit run app.py`
2. Click "Upload File" in the sidebar
3. Select one of these example files
4. Explore the visualizations!

## Creating Your Own Data

### Option 1: Excel
Create an Excel file with these columns:
```
| Project | Start Date | Due Date | Status | Owner | Priority |
```

### Option 2: Jira Export
1. Export issues from Jira to CSV
2. Optionally add start dates using `scripts/add_dates_to_jira.py`
3. Upload directly to the dashboard

### Option 3: Generate Example
Run the example generator:
```bash
python scripts/create_example.py
```
