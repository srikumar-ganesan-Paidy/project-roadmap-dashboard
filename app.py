import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff
from datetime import datetime, timedelta
import os

# Page configuration
st.set_page_config(
    page_title="Engineering Project Roadmap",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with Paidy branding
st.markdown("""
    <style>
    /* Import Paidy font */
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@300;400;500;700&display=swap');

    /* Global font */
    html, body, [class*="css"] {
        font-family: 'Noto Sans JP', Helvetica, sans-serif;
    }

    /* Main container */
    .main > div {
        padding-top: 2rem;
        background-color: #fafafa;
    }

    /* Headers with Paidy gradient */
    h1, h2, h3 {
        background: linear-gradient(135deg, #e5258c 0%, #823cd7 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 700;
    }

    h1 {
        font-size: 2.5rem !important;
        margin-bottom: 1.5rem !important;
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #cfd4d8;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #404042;
        background: none;
        -webkit-text-fill-color: #404042;
    }

    /* Metric cards with Paidy styling */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        color: #823cd7;
    }

    [data-testid="stMetricLabel"] {
        color: #404042;
        font-weight: 500;
    }

    /* Buttons with Paidy style */
    .stButton > button {
        background: linear-gradient(135deg, #e5258c 0%, #823cd7 100%);
        color: white;
        border: none;
        border-radius: 28px;
        padding: 0.75rem 2rem;
        font-weight: 500;
        transition: all 0.2s ease;
        box-shadow: 0 4px 14px rgba(130, 60, 215, 0.3);
    }

    .stButton > button:hover {
        box-shadow: 0 6px 20px rgba(130, 60, 215, 0.4);
        transform: translateY(-2px);
    }

    /* Download button */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #e5258c 0%, #823cd7 100%);
        color: white;
        border: none;
        border-radius: 28px;
        padding: 0.75rem 2rem;
        font-weight: 500;
        transition: all 0.2s ease;
        box-shadow: 0 4px 14px rgba(130, 60, 215, 0.3);
    }

    .stDownloadButton > button:hover {
        box-shadow: 0 6px 20px rgba(130, 60, 215, 0.4);
        transform: translateY(-2px);
    }

    /* Alert boxes */
    .stAlert {
        margin-top: 1rem;
        border-radius: 20px;
        border-left: 4px solid #e5258c;
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        border-radius: 20px;
        border: 2px dashed #cfd4d8;
        padding: 24px;
        background-color: #ffffff;
    }

    /* Radio buttons */
    .stRadio > label {
        color: #404042;
        font-weight: 500;
    }

    /* Select boxes */
    .stSelectbox label {
        color: #404042;
        font-weight: 500;
    }

    /* Dataframe */
    [data-testid="stDataFrame"] {
        border-radius: 20px;
        overflow: hidden;
    }

    /* Expander */
    .streamlit-expanderHeader {
        background-color: #ffffff;
        border-radius: 20px;
        border: 1px solid #cfd4d8;
        color: #404042;
        font-weight: 500;
    }

    /* Divider */
    hr {
        border-color: #cfd4d8;
        margin: 2rem 0;
    }

    /* Info box */
    .element-container .stMarkdown p {
        color: #404042;
    }
    </style>
    """, unsafe_allow_html=True)

def normalize_jira_columns(df):
    """Normalize Jira export column names to match expected format"""
    column_mapping = {}

    # Map project/summary columns
    for col in df.columns:
        col_lower = col.lower().strip()
        if col_lower in ['summary', 'issue key', 'key', 'issue', 'task']:
            column_mapping[col] = 'Project'
            break

    # Map due date columns (case-insensitive)
    for col in df.columns:
        col_lower = col.lower().strip()
        if col_lower in ['due date', 'duedate', 'due']:
            column_mapping[col] = 'Due Date'
            break

    # Map start date columns
    for col in df.columns:
        col_lower = col.lower().strip()
        if col_lower in ['start date', 'startdate', 'start', 'created']:
            column_mapping[col] = 'Start Date'
            break

    # Map status columns
    for col in df.columns:
        col_lower = col.lower().strip()
        if col_lower == 'status':
            column_mapping[col] = 'Status'
            break

    # Map assignee/owner columns
    for col in df.columns:
        col_lower = col.lower().strip()
        if col_lower in ['assignee', 'owner', 'assigned to']:
            column_mapping[col] = 'Owner'
            break

    # Map priority columns
    for col in df.columns:
        col_lower = col.lower().strip()
        if col_lower == 'priority':
            column_mapping[col] = 'Priority'
            break

    # Apply column mapping
    if column_mapping:
        df = df.rename(columns=column_mapping)
        st.info(f"✓ Auto-mapped Jira columns: {', '.join([f'`{k}` → `{v}`' for k, v in column_mapping.items()])}")

    return df

def validate_excel_data(df):
    """Validate uploaded Excel data"""
    required_columns = ['Project', 'Due Date']

    # Check if required columns exist
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        return False, f"Missing required columns: {', '.join(missing_columns)}. Available columns: {', '.join(df.columns)}"

    # Check if Project column has data
    if df['Project'].isna().all():
        return False, "Project column is empty"

    # Check if Due Date column has data
    if df['Due Date'].isna().all():
        return False, "Due Date column is empty"

    return True, "Data is valid"

def parse_dates(df):
    """Parse dates and handle various date formats"""
    try:
        df['Due Date'] = pd.to_datetime(df['Due Date'], errors='coerce')

        # Remove rows with invalid dates
        invalid_dates = df['Due Date'].isna().sum()
        if invalid_dates > 0:
            st.warning(f"⚠️ {invalid_dates} row(s) with invalid dates were removed")
            df = df.dropna(subset=['Due Date'])

        return df
    except Exception as e:
        st.error(f"Error parsing dates: {str(e)}")
        return None

def add_start_date(df):
    """Add start date if not provided (assume 3 months before due date by default)"""
    if 'Start Date' not in df.columns:
        df['Start Date'] = df['Due Date'] - timedelta(days=90)
    else:
        df['Start Date'] = pd.to_datetime(df['Start Date'], errors='coerce')
        # If start date is missing, use 3 months before due date
        df['Start Date'] = df['Start Date'].fillna(df['Due Date'] - timedelta(days=90))

    return df

def add_default_values(df):
    """Add default values for optional columns"""
    # Add Status if not present
    if 'Status' not in df.columns:
        df['Status'] = 'Not Started'

    # Add Owner if not present
    if 'Owner' not in df.columns:
        df['Owner'] = 'Unassigned'

    # Add Priority if not present
    if 'Priority' not in df.columns:
        df['Priority'] = 'Medium'

    return df

def create_gantt_chart(df, group_by='Status'):
    """Create Gantt chart visualization"""
    # Fill NaN values in grouping column with 'Unassigned'
    df[group_by] = df[group_by].fillna('Unassigned')

    # Convert to string to handle any numeric or mixed types
    df[group_by] = df[group_by].astype(str)

    # Prepare data for Gantt chart
    gantt_data = []

    for idx, row in df.iterrows():
        resource_value = str(row[group_by]) if pd.notna(row[group_by]) else 'Unassigned'
        gantt_data.append(dict(
            Task=row['Project'],
            Start=row['Start Date'],
            Finish=row['Due Date'],
            Resource=resource_value
        ))

    # Get all unique values from the data that will actually be in the chart
    unique_values = [item['Resource'] for item in gantt_data]
    unique_values = list(set(unique_values))  # Remove duplicates

    # Predefined colors using Paidy branding (lighter/pastel variants) - matching your actual Jira statuses
    predefined_colors = {
        # Your actual status values from Jira
        'In Progress': 'rgb(255, 182, 217)',     # Light Paidy pink
        'NEEDS REVIEW': 'rgb(255, 220, 150)',    # Light amber/yellow - distinct from Deploy
        'Needs Deploy': 'rgb(150, 200, 250)',    # Light blue - very different from Review
        'QA': 'rgb(200, 180, 235)',              # Light Paidy purple
        # Generic status colors (for other data)
        'Not Started': 'rgb(230, 233, 236)',     # Very light gray
        'Completed': 'rgb(180, 235, 180)',       # Light green
        'Delayed': 'rgb(255, 180, 180)',         # Light red (pastel)
        'On Hold': 'rgb(240, 200, 200)',         # Light pink-gray
        # Priority colors (lighter gradient from pink to purple)
        'Critical': 'rgb(255, 182, 217)',        # Light Paidy pink
        'High': 'rgb(242, 185, 225)',            # Light pink-purple blend
        'Highest': 'rgb(255, 182, 217)',         # Light Paidy pink
        'Medium': 'rgb(225, 190, 230)',          # Light mid purple
        'Low': 'rgb(210, 190, 235)',             # Light purple
        'Lowest': 'rgb(200, 180, 235)',          # Light Paidy purple
        # Common
        'Unassigned': 'rgb(230, 233, 236)',      # Very light gray
    }

    # Create color map with ALL values in the data - using lighter Paidy palette
    colors = {}
    default_colors = [
        'rgb(255, 182, 217)',  # Light Paidy pink
        'rgb(200, 180, 235)',  # Light Paidy purple
        'rgb(242, 185, 225)',  # Light pink-purple blend 1
        'rgb(225, 190, 230)',  # Light pink-purple blend 2
        'rgb(150, 200, 250)',  # Light Paidy blue
        'rgb(120, 180, 240)',  # Light mid blue
        'rgb(255, 200, 220)',  # Very light pink
        'rgb(210, 195, 240)',  # Very light purple
        'rgb(170, 210, 255)',  # Very light blue
        'rgb(255, 215, 230)',  # Pale pink
        'rgb(220, 200, 240)',  # Pale purple
        'rgb(190, 220, 255)'   # Pale blue
    ]
    color_idx = 0

    # Ensure every unique value gets a color
    for value in unique_values:
        value_str = str(value)
        if value_str in predefined_colors:
            colors[value_str] = predefined_colors[value_str]
        else:
            colors[value_str] = default_colors[color_idx % len(default_colors)]
            color_idx += 1

    fig = ff.create_gantt(
        gantt_data,
        colors=colors,
        index_col='Resource',
        show_colorbar=True,
        group_tasks=True,
        showgrid_x=True,
        showgrid_y=True,
        height=max(400, len(df) * 40)
    )

    # Get current year
    current_year = datetime.now().year
    today = datetime.now()

    # Set x-axis range to show full year - disable default range selector
    fig.update_xaxes(
        range=[f'{current_year}-01-01', f'{current_year}-12-31'],
        tickformat='%b',  # Show month names
        dtick='M1',  # One tick per month
        tickmode='linear',
        rangeselector=dict(visible=False),  # Explicitly hide default range selector
        rangeslider=dict(visible=False)
    )

    # Add vertical line for today (Paidy pink)
    fig.add_vline(
        x=today.timestamp() * 1000,  # Plotly uses milliseconds
        line_dash="dash",
        line_color="#e5258c",  # Paidy pink
        line_width=3,
        annotation_text="Today",
        annotation_position="top",
        annotation_font_color="#e5258c",
        annotation_font_size=12,
        annotation_font_family="Noto Sans JP, Helvetica, sans-serif"
    )

    # Add quarter annotations
    quarters = [
        {'start': f'{current_year}-01-01', 'end': f'{current_year}-03-31', 'label': 'Q1'},
        {'start': f'{current_year}-04-01', 'end': f'{current_year}-06-30', 'label': 'Q2'},
        {'start': f'{current_year}-07-01', 'end': f'{current_year}-09-30', 'label': 'Q3'},
        {'start': f'{current_year}-10-01', 'end': f'{current_year}-12-31', 'label': 'Q4'}
    ]

    # Add quarter backgrounds and labels
    for i, q in enumerate(quarters):
        # Add subtle background color for alternate quarters
        if i % 2 == 0:
            fig.add_vrect(
                x0=q['start'],
                x1=q['end'],
                fillcolor="lightgray",
                opacity=0.1,
                layer="below",
                line_width=0
            )

        # Add quarter label at the top (Paidy purple)
        quarter_mid = pd.Timestamp(q['start']) + (pd.Timestamp(q['end']) - pd.Timestamp(q['start'])) / 2
        fig.add_annotation(
            x=quarter_mid,
            y=1.03,  # Positioned below range selector (which is at 1.15)
            yref="paper",
            text=f"<b>{q['label']}</b>",
            showarrow=False,
            font=dict(size=14, color="#823cd7", family="Noto Sans JP, Helvetica, sans-serif"),
            xanchor="center"
        )

    # Calculate forward-looking date ranges for buttons
    current_month_start = today.replace(day=1)
    month_1_end = (current_month_start + timedelta(days=32)).replace(day=1) - timedelta(days=1)
    month_3_end = (current_month_start + timedelta(days=95)).replace(day=1) - timedelta(days=1)
    month_6_end = (current_month_start + timedelta(days=185)).replace(day=1) - timedelta(days=1)

    fig.update_layout(
        title=f"Project Roadmap - Gantt Chart (Grouped by {group_by})",
        xaxis_title="Timeline",
        font=dict(size=12),
        hovermode='closest',
        margin=dict(t=140),  # Increased top margin for range selector and quarter labels
        updatemenus=[
            dict(
                type="buttons",
                direction="left",
                buttons=list([
                    dict(
                        args=[{"xaxis.range": [current_month_start.strftime('%Y-%m-%d'), month_1_end.strftime('%Y-%m-%d')]}],
                        label="1m",
                        method="relayout"
                    ),
                    dict(
                        args=[{"xaxis.range": [current_month_start.strftime('%Y-%m-%d'), month_3_end.strftime('%Y-%m-%d')]}],
                        label="3m",
                        method="relayout"
                    ),
                    dict(
                        args=[{"xaxis.range": [current_month_start.strftime('%Y-%m-%d'), month_6_end.strftime('%Y-%m-%d')]}],
                        label="6m",
                        method="relayout"
                    ),
                    dict(
                        args=[{"xaxis.range": [f'{current_year}-01-01', f'{current_year}-12-31']}],
                        label="All",
                        method="relayout"
                    ),
                ]),
                pad={"r": 10, "t": 10},
                showactive=True,
                active=3,  # Set "All" as default (index 3)
                x=0.0,
                xanchor="left",
                y=1.15,
                yanchor="top",
                bgcolor="rgba(255, 255, 255, 0.9)",
                bordercolor="#cfd4d8",
                borderwidth=1,
                font=dict(size=10)
            ),
        ]
    )

    return fig

def create_timeline_chart(df):
    """Create timeline bar chart"""
    fig = px.timeline(
        df,
        x_start='Start Date',
        x_end='Due Date',
        y='Project',
        color='Status' if 'Status' in df.columns else None,
        hover_data=['Owner', 'Priority'] if 'Owner' in df.columns else None,
        title="Project Timeline"
    )

    fig.update_layout(
        height=max(400, len(df) * 40),
        xaxis_title="Date",
        yaxis_title="Project",
        showlegend=True,
        hovermode='closest'
    )

    fig.update_yaxes(autorange="reversed")

    return fig

def calculate_metrics(df):
    """Calculate project metrics"""
    today = datetime.now()

    metrics = {
        'total_projects': len(df),
        'upcoming': len(df[df['Due Date'] > today]),
        'overdue': len(df[df['Due Date'] < today]),
        'this_month': len(df[
            (df['Due Date'].dt.month == today.month) &
            (df['Due Date'].dt.year == today.year)
        ])
    }

    return metrics

def main():
    # Branded header
    st.markdown("""
        <div style="text-align: center; padding: 2rem 0 1rem 0;">
            <h1 style="font-size: 3rem; margin-bottom: 0.5rem;">
                Engineering Project Roadmap
            </h1>
            <p style="color: #404042; font-size: 1.1rem; font-weight: 400;">Upload your project file (Excel or CSV) to visualize your roadmap</p>
        </div>
    """, unsafe_allow_html=True)

    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")

        # File upload
        uploaded_file = st.file_uploader(
            "Upload File (Excel or CSV)",
            type=['xlsx', 'xls', 'csv'],
            help="Upload an Excel or CSV file with columns: Project, Due Date, Start Date (optional), Status (optional), Owner (optional), Priority (optional)"
        )

        st.markdown("---")

        # View options
        st.header("📈 View Options")
        chart_type = st.radio(
            "Chart Type",
            ["Gantt Chart", "Timeline"],
            help="Choose visualization type"
        )

        # Grouping option for Gantt chart
        if chart_type == "Gantt Chart":
            group_by = st.selectbox(
                "Group By",
                ["Status", "Owner", "Priority"],
                help="Choose how to group projects in Gantt chart"
            )
        else:
            group_by = None

        # Placeholder for filters (will be populated after file upload)
        st.markdown("---")
        st.header("🔍 Filters")
        filter_placeholder = st.empty()

    # Main content
    if uploaded_file is not None:
        try:
            # Read file (Excel or CSV)
            file_extension = uploaded_file.name.split('.')[-1].lower()
            if file_extension == 'csv':
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)

            # Normalize Jira column names
            df = normalize_jira_columns(df)

            # Validate data
            is_valid, message = validate_excel_data(df)

            if not is_valid:
                st.error(f"❌ {message}")
                st.info("Please ensure your file has the required columns: Project, Due Date")
                return

            # Parse dates
            df = parse_dates(df)
            if df is None or len(df) == 0:
                st.error("No valid data found after date parsing")
                return

            # Add start dates if not present
            df = add_start_date(df)

            # Add default values for optional columns
            df = add_default_values(df)

            # Sort by due date
            df = df.sort_values('Due Date')

            # Store original dataframe
            df_original = df.copy()

            # Add filters in sidebar
            with filter_placeholder.container():
                st.subheader("📅 Date Range")
                date_min = df['Due Date'].min().date()
                date_max = df['Due Date'].max().date()

                col1, col2 = st.columns(2)
                with col1:
                    start_date = st.date_input("From", value=date_min, min_value=date_min, max_value=date_max)
                with col2:
                    end_date = st.date_input("To", value=date_max, min_value=date_min, max_value=date_max)

                st.markdown("---")
                st.subheader("📊 Status")
                status_options = ['All'] + sorted(df['Status'].unique().tolist())
                selected_status = st.multiselect(
                    "Filter by Status",
                    options=status_options[1:],
                    default=status_options[1:],
                    help="Select statuses to display"
                )

                st.markdown("---")
                st.subheader("👤 Owner")
                owner_options = ['All'] + sorted(df['Owner'].unique().tolist())
                selected_owners = st.multiselect(
                    "Filter by Owner",
                    options=owner_options[1:],
                    default=owner_options[1:],
                    help="Select owners to display"
                )

                st.markdown("---")
                st.subheader("⭐ Priority")
                priority_options = ['All'] + sorted(df['Priority'].unique().tolist())
                selected_priorities = st.multiselect(
                    "Filter by Priority",
                    options=priority_options[1:],
                    default=priority_options[1:],
                    help="Select priorities to display"
                )

            # Apply filters
            df = df_original.copy()
            df = df[(df['Due Date'].dt.date >= start_date) & (df['Due Date'].dt.date <= end_date)]
            if selected_status:
                df = df[df['Status'].isin(selected_status)]
            if selected_owners:
                df = df[df['Owner'].isin(selected_owners)]
            if selected_priorities:
                df = df[df['Priority'].isin(selected_priorities)]

            # Check if filtered data is empty
            if len(df) == 0:
                st.warning("⚠️ No projects match the selected filters. Please adjust your filter criteria.")
                st.stop()

            # Calculate metrics
            metrics = calculate_metrics(df)

            # Display metrics
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric("Total Projects", metrics['total_projects'])

            with col2:
                st.metric("Upcoming", metrics['upcoming'], delta=None)

            with col3:
                st.metric("Overdue", metrics['overdue'], delta=None, delta_color="inverse")

            with col4:
                st.metric("Due This Month", metrics['this_month'])

            st.markdown("---")

            # Display chart
            if chart_type == "Gantt Chart":
                fig = create_gantt_chart(df, group_by=group_by)
            else:
                fig = create_timeline_chart(df)

            st.plotly_chart(fig, use_container_width=True)

            # Add color legend in sidebar
            with st.sidebar:
                st.markdown("---")
                st.header("🎨 Color Legend")

                # Get unique values from the grouping column
                unique_values = sorted(df[group_by].unique()) if chart_type == "Gantt Chart" else sorted(df['Status'].unique())

                # Color mapping (same as in create_gantt_chart)
                predefined_colors = {
                    'In Progress': '#FFB6D9',
                    'NEEDS REVIEW': '#FFDC96',
                    'Needs Deploy': '#96C8FA',
                    'QA': '#C8B4EB',
                    'Not Started': '#E6E9EC',
                    'Completed': '#B4EBB4',
                    'Delayed': '#FFB4B4',
                    'On Hold': '#F0C8C8',
                    'Critical': '#FFB6D9',
                    'High': '#F2B9E1',
                    'Highest': '#FFB6D9',
                    'Medium': '#E1BEE6',
                    'Low': '#D2BEEB',
                    'Lowest': '#C8B4EB',
                    'Unassigned': '#E6E9EC',
                }

                default_colors = [
                    '#FFB6D9', '#C8B4EB', '#F2B9E1', '#E1BEE6',
                    '#96C8FA', '#78B4F0', '#FAC8DC', '#D2C3F0', '#AAD2FF'
                ]

                for idx, value in enumerate(unique_values):
                    color = predefined_colors.get(str(value), default_colors[idx % len(default_colors)])
                    st.markdown(f"""
                        <div style="display: flex; align-items: center; margin-bottom: 8px;">
                            <div style="width: 20px; height: 20px; background-color: {color}; border-radius: 4px; margin-right: 10px; border: 1px solid #cfd4d8;"></div>
                            <span style="color: #404042; font-size: 0.9rem;">{value}</span>
                        </div>
                    """, unsafe_allow_html=True)

                st.markdown("---")
                st.header("📊 Quick Stats")
                st.metric("Filtered Projects", len(df))
                st.metric("Total in File", len(df_original))

            st.markdown("---")

            # Display data table
            st.subheader("📋 Project Details")

            # Format dates for display
            display_df = df.copy()
            display_df['Start Date'] = display_df['Start Date'].dt.strftime('%Y-%m-%d')
            display_df['Due Date'] = display_df['Due Date'].dt.strftime('%Y-%m-%d')

            # Add days until due
            today = datetime.now()
            df['Days Until Due'] = (df['Due Date'] - today).dt.days
            display_df['Days Until Due'] = df['Days Until Due']

            st.dataframe(
                display_df,
                use_container_width=True,
                hide_index=True
            )

            # Download processed data
            st.markdown("---")
            col1, col2 = st.columns([1, 5])
            with col1:
                csv = display_df.to_csv(index=False)
                st.download_button(
                    label="📥 Download CSV",
                    data=csv,
                    file_name="project_roadmap.csv",
                    mime="text/csv"
                )

        except Exception as e:
            st.error(f"❌ Error processing file: {str(e)}")
            st.info("Please check your file format and try again")

    else:
        # Show message in filter placeholder when no file uploaded
        with filter_placeholder.container():
            st.info("📁 Upload a file to see filters")

        # Show example when no file is uploaded
        st.info("👆 Upload an Excel or CSV file to get started")

        with st.expander("📖 See Example Data Format"):
            example_data = {
                'Project': ['Project Alpha', 'Project Beta', 'Project Gamma'],
                'Start Date': ['2024-01-01', '2024-02-01', '2024-03-01'],
                'Due Date': ['2024-06-30', '2024-08-15', '2024-12-31'],
                'Status': ['In Progress', 'Not Started', 'In Progress'],
                'Owner': ['John Doe', 'Jane Smith', 'Bob Johnson'],
                'Priority': ['High', 'Medium', 'Low']
            }
            st.dataframe(pd.DataFrame(example_data), use_container_width=True)

if __name__ == "__main__":
    main()
