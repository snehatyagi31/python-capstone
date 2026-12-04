# Student Attendance Management & Defaulter Report

## Overview
A Python-based system to manage student attendance and generate defaulter reports from self-created attendance records (40 students × 30 days).

## Features
- Load attendance data from CSV
- Calculate individual attendance percentages
- Identify defaulters (attendance < 75%)
- Generate summary statistics
- Export detailed reports (CSV)
- Create visualization charts (PNG)

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the system:
   ```bash
   python attendance_system.py
   ```

## Output Files
- `full_attendance_report.csv` - Complete report with percentages
- `defaulter_report.csv` - List of students below threshold
- `attendance_distribution.png` - Histogram of attendance
- `status_pie_chart.png` - Regular vs Defaulter pie chart
- `top_bottom_students.png` - Top and bottom performers

## Dataset
Self-created CSV with 40 students and 30 days of attendance (1=Present, 0=Absent).

## Domain
Education - Student Attendance Tracking
