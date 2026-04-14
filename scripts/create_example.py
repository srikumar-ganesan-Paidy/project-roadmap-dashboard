"""
Script to create an example Excel file for testing the dashboard
Run this after installing requirements.txt
"""

import pandas as pd
from datetime import datetime, timedelta
import os

def create_example_file():
    # Create example data
    today = datetime.now()

    data = {
        'Project': [
            'Project Alpha - API Development',
            'Project Beta - UI Redesign',
            'Project Gamma - Database Migration',
            'Project Delta - Security Audit',
            'Project Epsilon - Performance Optimization',
            'Project Zeta - Mobile App Launch'
        ],
        'Start Date': [
            today - timedelta(days=60),
            today - timedelta(days=30),
            today + timedelta(days=10),
            today - timedelta(days=45),
            today + timedelta(days=5),
            today + timedelta(days=30)
        ],
        'Due Date': [
            today + timedelta(days=30),
            today + timedelta(days=45),
            today + timedelta(days=90),
            today + timedelta(days=15),
            today + timedelta(days=60),
            today + timedelta(days=120)
        ],
        'Status': [
            'In Progress',
            'In Progress',
            'Not Started',
            'In Progress',
            'Not Started',
            'Not Started'
        ],
        'Owner': [
            'John Doe',
            'Jane Smith',
            'Bob Johnson',
            'Alice Williams',
            'Charlie Brown',
            'Diana Prince'
        ],
        'Priority': [
            'High',
            'Medium',
            'High',
            'Critical',
            'Medium',
            'Low'
        ]
    }

    df = pd.DataFrame(data)

    # Create data/examples directory if it doesn't exist
    output_dir = 'data/examples'
    os.makedirs(output_dir, exist_ok=True)

    # Save to Excel
    filename = os.path.join(output_dir, 'example_projects.xlsx')
    df.to_excel(filename, index=False)
    print(f"✅ Example Excel file created: {filename}")
    print(f"   - {len(df)} projects")
    print(f"   - Columns: {', '.join(df.columns)}")

if __name__ == "__main__":
    create_example_file()
