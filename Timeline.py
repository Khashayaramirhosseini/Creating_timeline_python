"""
Project Timeline Visualization Tool
Creates beautiful interactive and static timelines for project planning
"""

import plotly.figure_factory as ff
import plotly.express as px
import pandas as pd
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Rectangle
import numpy as np


def create_plotly_gantt_timeline(tasks_data, title="Project Timeline"):
    """
    Create an interactive Gantt chart timeline using Plotly
    
    Args:
        tasks_data: List of dictionaries with keys: 'Task', 'Start', 'Finish', 'Status'
        title: Title for the timeline
    
    Returns:
        Plotly figure object
    """
    df = pd.DataFrame(tasks_data)
    
    # Create Gantt chart
    fig = ff.create_gantt(
        df,
        index_col='Status',
        show_colorbar=True,
        group_tasks=True,
        title=title,
        showgrid_x=True,
        showgrid_y=True,
        bar_width=0.3,
        height=500
    )
    
    # Get all unique start and end dates
    start_dates = pd.to_datetime(df['Start']).tolist()
    finish_dates = pd.to_datetime(df['Finish']).tolist()
    all_dates = sorted(set(start_dates + finish_dates))
    
    # Create tick values and labels for exact dates
    tickvals = all_dates
    ticktext = [date.strftime('%b %d\n%Y') for date in all_dates]
    
    # Update layout for better appearance with prominent gridlines
    fig.update_layout(
        xaxis_title="Timeline",
        font=dict(size=12),
        plot_bgcolor='white',
        paper_bgcolor='white',
        hovermode='closest',
        xaxis=dict(
            showgrid=True,
            gridwidth=2,
            gridcolor='LightGray',
            tickmode='array',
            tickvals=tickvals,
            ticktext=ticktext,
            tickangle=-45,
            minor=dict(
                showgrid=True,
                gridwidth=1,
                gridcolor='LightPink',
                dtick=7*24*60*60*1000  # Weekly minor gridlines (7 days in milliseconds)
            )
        ),
        yaxis=dict(
            showgrid=True,
            gridwidth=1,
            gridcolor='LightGray'
        )
    )
    
    return fig


def create_matplotlib_timeline(events, title="Project Timeline", figsize=(14, 8)):
    """
    Create a clean, modern timeline using Matplotlib
    
    Args:
        events: List of dictionaries with keys: 'name', 'date', 'category' (optional)
        title: Title for the timeline
        figsize: Figure size tuple
    
    Returns:
        Matplotlib figure and axis objects
    """
    fig, ax = plt.subplots(figsize=figsize)
    
    # Sort events by date
    events_sorted = sorted(events, key=lambda x: x['date'])
    
    # Extract data
    dates = [e['date'] for e in events_sorted]
    names = [e['name'] for e in events_sorted]
    categories = [e.get('category', 'Default') for e in events_sorted]
    
    # Create color map for categories
    unique_categories = list(set(categories))
    colors = plt.cm.Set3(np.linspace(0, 1, len(unique_categories)))
    category_colors = dict(zip(unique_categories, colors))
    
    # Plot timeline
    y_pos = 0
    for i, (date, name, category) in enumerate(zip(dates, names, categories)):
        # Alternate positions for better readability
        y = y_pos if i % 2 == 0 else y_pos + 0.5
        
        color = category_colors[category]
        
        # Plot point
        ax.scatter(date, y, s=200, c=[color], alpha=0.8, edgecolors='black', linewidth=2, zorder=3)
        
        # Add vertical line
        ax.plot([date, date], [0, y], 'k--', alpha=0.3, linewidth=1)
        
        # Add label
        if i % 2 == 0:
            ax.text(date, y - 0.15, name, ha='center', va='top', fontsize=10, 
                   bbox=dict(boxstyle='round,pad=0.5', facecolor=color, alpha=0.7))
        else:
            ax.text(date, y + 0.15, name, ha='center', va='bottom', fontsize=10,
                   bbox=dict(boxstyle='round,pad=0.5', facecolor=color, alpha=0.7))
    
    # Main timeline line
    ax.axhline(y=y_pos, color='black', linewidth=2, zorder=1)
    
    # Formatting
    ax.set_ylim(-0.5, 1.5)
    ax.set_xlabel('Date', fontsize=12, fontweight='bold')
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
    ax.grid(True, axis='x', alpha=0.3, linestyle='--')
    ax.set_yticks([])
    
    # Format x-axis dates
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
    plt.xticks(rotation=45, ha='right')
    
    # Add legend
    legend_elements = [plt.Line2D([0], [0], marker='o', color='w', 
                                 markerfacecolor=category_colors[cat], 
                                 markersize=10, label=cat)
                      for cat in unique_categories]
    ax.legend(handles=legend_elements, loc='upper left', framealpha=0.9)
    
    plt.tight_layout()
    return fig, ax


def create_thesis_timeline_example():
    """
    Example timeline for a thesis project
    """
    # Example 1: Gantt chart for tasks
    tasks = [
        dict(Task="Literature Review", Start='2024-09-01', Finish='2024-10-31', Status='Completed'),
        dict(Task="Data Collection", Start='2024-10-01', Finish='2024-11-30', Status='Completed'),
        dict(Task="Data Processing", Start='2024-11-01', Finish='2024-12-15', Status='In Progress'),
        dict(Task="Model Development", Start='2024-12-01', Finish='2025-01-31', Status='Planned'),
        dict(Task="Experiments & Analysis", Start='2025-01-15', Finish='2025-03-15', Status='Planned'),
        dict(Task="Results Visualization", Start='2025-02-15', Finish='2025-03-31', Status='Planned'),
        dict(Task="Thesis Writing", Start='2025-03-01', Finish='2025-05-15', Status='Planned'),
        dict(Task="Review & Revision", Start='2025-05-01', Finish='2025-06-15', Status='Planned'),
        dict(Task="Final Submission", Start='2025-06-15', Finish='2025-06-30', Status='Planned'),
    ]
    
    # Create Gantt chart
    fig_gantt = create_plotly_gantt_timeline(tasks, "Thesis Project Timeline - Gantt View")
    fig_gantt.write_html("timeline_gantt.html")
    fig_gantt.show()
    
    # Example 2: Milestone timeline
    milestones = [
        {'name': 'Project Start', 'date': datetime(2024, 9, 1), 'category': 'Milestone'},
        {'name': 'Literature Review Complete', 'date': datetime(2024, 10, 31), 'category': 'Milestone'},
        {'name': 'Data Collection Done', 'date': datetime(2024, 11, 30), 'category': 'Milestone'},
        {'name': 'Proposal Defense', 'date': datetime(2024, 12, 15), 'category': 'Defense'},
        {'name': 'Model Development Complete', 'date': datetime(2025, 1, 31), 'category': 'Milestone'},
        {'name': 'Experiments Finished', 'date': datetime(2025, 3, 15), 'category': 'Milestone'},
        {'name': 'Draft Submission', 'date': datetime(2025, 5, 15), 'category': 'Submission'},
        {'name': 'Final Defense', 'date': datetime(2025, 6, 15), 'category': 'Defense'},
        {'name': 'Thesis Submission', 'date': datetime(2025, 6, 30), 'category': 'Submission'},
    ]
    
    # Create milestone timeline
    fig_milestone, ax_milestone = create_matplotlib_timeline(
        milestones, 
        "Thesis Project Timeline - Milestones"
    )
    plt.savefig("timeline_milestones.png", dpi=300, bbox_inches='tight')
    plt.show()
    
    print("✓ Timeline visualizations created successfully!")
    print("  - timeline_gantt.html (interactive Gantt chart)")
    print("  - timeline_milestones.png (milestone timeline)")

def create_thesis_timeline():
    """
    Create timeline for your actual thesis project
    """
    tasks = [
        dict(Task="Literature Review", Start='2025-11-15', Finish='2025-11-30', Status='In Progress'),
        dict(Task="Data understanding and exploration", Start='2025-12-01', Finish='2025-12-08', Status='In Progress'),
        dict(Task="Unified Preprocessing Pipeline Development", Start='2025-12-01', Finish='2025-12-23', Status='In Progress'),
        dict(Task="Design and Implementation of the Multi-Task Model", Start='2026-01-04', Finish='2026-01-31', Status='Planned'),
        dict(Task="Model Training and Hyperparameter Tuning", Start='2026-01-15', Finish='2026-02-15', Status='Planned'),
        dict(Task="Cross-Dataset Generalization Experiments", Start='2026-02-15', Finish='2026-02-28', Status='Planned'),
        dict(Task="Interpretation and Alignment Analysis", Start='2026-03-01', Finish='2026-03-07', Status='Planned'),
        dict(Task="Final Evaluation and Reporting", Start='2026-03-08', Finish='2026-03-31', Status='Planned'),
    ]
    fig = create_plotly_gantt_timeline(tasks, "Thesis Project Timeline")
    fig.write_html("thesis_timeline_gantt.html")
    fig.show()
    print("✓ Your thesis timeline has been created!")
    print("  - thesis_timeline_gantt.html (interactive Gantt chart)")

def create_custom_timeline(tasks=None, milestones=None):
    """
    Create custom timeline with your own data
    
    Args:
        tasks: List of task dictionaries for Gantt chart
        milestones: List of milestone dictionaries for timeline
    """
    if tasks:
        fig = create_plotly_gantt_timeline(tasks, "Custom Project Timeline")
        fig.write_html("custom_timeline_gantt.html")
        fig.show()
        print("✓ Gantt chart saved to custom_timeline_gantt.html")
    
    if milestones:
        fig, ax = create_matplotlib_timeline(milestones, "Custom Milestones Timeline")
        plt.savefig("custom_timeline_milestones.png", dpi=300, bbox_inches='tight')
        plt.show()
        print("✓ Milestone timeline saved to custom_timeline_milestones.png")


if __name__ == "__main__":
    print("=" * 60)
    print("Project Timeline Visualization Tool")
    print("=" * 60)
    print("\nGenerating your thesis timeline...")
    
    # Create your thesis timeline
    create_thesis_timeline()
    
    print("\n" + "=" * 60)
    print("To create your own timeline, use:")
    print("  - create_plotly_gantt_timeline() for Gantt charts")
    print("  - create_matplotlib_timeline() for milestone timelines")
    print("  - create_custom_timeline() with your own data")
    print("=" * 60)
