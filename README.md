# Project Roadmap Dashboard

A Streamlit-based dashboard for visualizing project roadmaps from Excel/CSV data with Gantt charts and timeline views.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-latest-red.svg)

## Features

- 📊 **Upload Excel/CSV** - Import project data from Excel or CSV files
- 📈 **Multiple Visualizations** - Gantt Chart and Timeline views
- 🎯 **Smart Filtering** - Filter by date range, status, owner, and priority
- 📋 **Auto-validation** - Automatic data validation and date parsing
- 📊 **Project Metrics** - Dashboard with total, upcoming, overdue, and due this month
- 🎨 **Paidy Branding** - Styled with Paidy colors and fonts
- 📥 **Export Data** - Download processed data as CSV
- 🔍 **Forward-looking Views** - 1m, 3m, 6m, and All time ranges

## Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git (for cloning)

### Installation

**Step 1: Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/project-roadmap-dashboard.git
cd project-roadmap-dashboard
```

**Step 2: Run the setup script**

On **macOS/Linux**:
```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

On **Windows**:
```cmd
scripts\setup.bat
```

The setup script will:
- ✅ Check Python installation
- ✅ Create virtual environment
- ✅ Install dependencies
- ✅ Create example data files

**Step 3: Run the dashboard**

On **macOS/Linux**:
```bash
source venv/bin/activate
streamlit run app.py
```

On **Windows**:
```cmd
venv\Scripts\activate
streamlit run app.py
```

The dashboard will automatically open in your browser at `http://localhost:8501`

**That's it!** Upload `data/examples/example_projects.xlsx` to test the dashboard.

## Project Structure

```
project-roadmap-dashboard/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
├── LICENSE                  # MIT License
├── app.py                   # Main Streamlit application
├── assets/                  # Static assets
│   └── logo-color-10th.svg  # Paidy logo
├── data/                    # Data directory
│   └── examples/            # Example data files
│       ├── example_projects.xlsx
│       ├── Jira.csv
│       └── Jira_with_dates.csv
├── scripts/                 # Utility scripts
│   ├── setup.sh            # macOS/Linux setup
│   ├── setup.bat           # Windows setup
│   ├── create_example.py   # Generate example data
│   └── add_dates_to_jira.py # Add dates to Jira exports
├── deployment/              # Deployment configurations
│   ├── Dockerfile          # Docker configuration
│   ├── docker-compose.yml  # Docker Compose
│   ├── AWS_DEPLOYMENT.md   # AWS deployment guide
│   └── .ebextensions/      # Elastic Beanstalk config
├── .streamlit/              # Streamlit configuration
│   └── config.toml
└── docs/                    # Additional documentation
```

## Data Format

### Required Columns

- **Project**: Project name (text)
- **Due Date**: Project due date (date format: YYYY-MM-DD, MM/DD/YYYY, etc.)

### Optional Columns

- **Start Date**: Project start date (defaults to 3 months before due date)
- **Status**: Project status (In Progress, Not Started, Completed, Delayed, On Hold)
- **Owner**: Project owner/assignee
- **Priority**: Project priority (High, Medium, Low, Critical, Highest, Lowest)

### Example Data

See `data/examples/example_projects.xlsx` for a sample file.

| Project | Start Date | Due Date | Status | Owner | Priority |
|---------|------------|----------|--------|-------|----------|
| Project Alpha | 2024-01-01 | 2024-06-30 | In Progress | John Doe | High |
| Project Beta | 2024-02-01 | 2024-08-15 | Not Started | Jane Smith | Medium |

### Jira Export Support

The dashboard automatically detects and maps Jira column names:
- `Summary` → `Project`
- `Due date` → `Due Date`
- `Assignee` → `Owner`

Use `scripts/add_dates_to_jira.py` to add start dates to Jira exports.

## Usage

1. **Launch** the dashboard with `streamlit run app.py`
2. **Upload** your Excel/CSV file using the sidebar
3. **Filter** projects by date range, status, owner, priority
4. **View** metrics at the top (Total, Upcoming, Overdue, Due This Month)
5. **Choose** visualization type (Gantt Chart or Timeline)
6. **Zoom** using range selector (1m, 3m, 6m, All)
7. **Group** Gantt chart by Status, Owner, or Priority
8. **Download** processed data as CSV

## Deployment

### Docker

```bash
cd deployment
docker-compose up
```

### AWS

See `deployment/AWS_DEPLOYMENT.md` for detailed AWS deployment options:
- AWS EC2
- AWS ECS with Fargate
- AWS App Runner
- AWS Elastic Beanstalk

## Development

### Adding New Features

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Style

- Follow PEP 8 guidelines
- Use descriptive variable names
- Add comments for complex logic
- Update README for new features

## Troubleshooting

### Date Parsing Issues
- Ensure dates are in a recognized format (YYYY-MM-DD, MM/DD/YYYY)
- Invalid dates will be reported and rows skipped

### Missing Columns Error
- Verify Excel file has at least "Project" and "Due Date" columns
- Column names are case-insensitive for Jira exports

### File Upload Failed
- Ensure file is .xlsx, .xls, or .csv format
- Check file is not corrupted
- Maximum file size: 200MB (Streamlit default)

## Technologies

- **[Streamlit](https://streamlit.io/)** - Web framework
- **[Plotly](https://plotly.com/python/)** - Interactive charts
- **[Pandas](https://pandas.pydata.org/)** - Data manipulation

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with ❤️ for Paidy Engineering teams
- Styled with Paidy brand colors and Noto Sans JP font
- Uses Plotly for interactive Gantt charts

## Support

For issues or questions:
- Open an issue in the repository
- Contact the Paidy Engineering team

---

**Made with [Claude Code](https://claude.com/claude-code)**
