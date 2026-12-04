"""
Student Attendance Management & Defaulter Report System
Domain: Education
Dataset: Self-created attendance records (40 students × 30 days)
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime

def load_data(filepath="attendance_data.csv"):
    """Load attendance data from CSV"""
    df = pd.read_csv(filepath)
    print(f"✓ Data loaded successfully: {len(df)} students, {len(df.columns)-2} days")
    return df

def calculate_attendance(df, threshold=75):
    """Calculate attendance percentage and identify defaulters"""
    day_columns = [col for col in df.columns if col.startswith("Day")]
    df["Days_Present"] = df[day_columns].sum(axis=1)
    df["Total_Days"] = len(day_columns)
    df["Attendance_Percentage"] = (df["Days_Present"] / df["Total_Days"]) * 100
    df["Status"] = df["Attendance_Percentage"].apply(
        lambda x: "Defaulter" if x < threshold else "Regular"
    )
    return df

def generate_summary(df):
    """Generate overall summary statistics"""
    total_students = len(df)
    defaulters = df[df["Status"] == "Defaulter"]
    regular = df[df["Status"] == "Regular"]
    
    summary = {
        "Total Students": total_students,
        "Regular Students": len(regular),
        "Defaulters": len(defaulters),
        "Defaulter Percentage": round((len(defaulters)/total_students)*100, 2),
        "Average Attendance %": round(df["Attendance_Percentage"].mean(), 2),
        "Highest Attendance %": round(df["Attendance_Percentage"].max(), 2),
        "Lowest Attendance %": round(df["Attendance_Percentage"].min(), 2)
    }
    return summary, defaulters

def print_report(df, summary, defaulters):
    """Print formatted reports"""
    print("\n" + "="*60)
    print("     STUDENT ATTENDANCE MANAGEMENT SYSTEM")
    print("          DEFAULTER REPORT")
    print("="*60)
    print(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-"*60)
    
    print("\n📊 OVERALL SUMMARY")
    for key, value in summary.items():
        print(f"  {key}: {value}")
    
    print("\n" + "-"*60)
    print("🚨 DEFAULTER LIST (Attendance < 75%)")
    print("-"*60)
    if len(defaulters) == 0:
        print("  No defaulters found! Excellent attendance.")
    else:
        print(defaulters[["Student_ID", "Name", "Days_Present", "Attendance_Percentage"]].to_string(index=False))
    
    print("\n" + "-"*60)
    print("📋 TOP 5 STUDENTS BY ATTENDANCE")
    print("-"*60)
    top5 = df.nlargest(5, "Attendance_Percentage")[["Student_ID", "Name", "Attendance_Percentage"]]
    print(top5.to_string(index=False))
    
    print("\n" + "="*60)

def save_reports(df, defaulters):
    """Save detailed reports to CSV"""
    df.to_csv("full_attendance_report.csv", index=False)
    defaulters.to_csv("defaulter_report.csv", index=False)
    print("\n✓ Reports saved: full_attendance_report.csv, defaulter_report.csv")

def generate_charts(df):
    """Generate visualization charts"""
    # Chart 1: Attendance Distribution
    plt.figure(figsize=(10, 6))
    plt.hist(df["Attendance_Percentage"], bins=10, color="#4CAF50", edgecolor="black", alpha=0.7)
    plt.axvline(x=75, color="red", linestyle="--", label="Defaulter Threshold (75%)")
    plt.title("Attendance Percentage Distribution", fontsize=14, fontweight="bold")
    plt.xlabel("Attendance Percentage")
    plt.ylabel("Number of Students")
    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig("attendance_distribution.png", dpi=150)
    plt.close()
    
    # Chart 2: Defaulter vs Regular
    status_counts = df["Status"].value_counts()
    plt.figure(figsize=(6, 6))
    colors = ["#4CAF50", "#F44336"]
    plt.pie(status_counts, labels=status_counts.index, autopct="%1.1f%%", 
            colors=colors, startangle=90, explode=(0, 0.05))
    plt.title("Regular vs Defaulter Students", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig("status_pie_chart.png", dpi=150)
    plt.close()
    
    # Chart 3: Top and Bottom students
    top_bottom = pd.concat([
        df.nlargest(5, "Attendance_Percentage"),
        df.nsmallest(5, "Attendance_Percentage")
    ])
    plt.figure(figsize=(10, 6))
    colors = ["#4CAF50"]*5 + ["#F44336"]*5
    plt.barh(top_bottom["Name"], top_bottom["Attendance_Percentage"], color=colors)
    plt.axvline(x=75, color="black", linestyle="--", alpha=0.7)
    plt.title("Top 5 and Bottom 5 Students by Attendance %", fontsize=14, fontweight="bold")
    plt.xlabel("Attendance Percentage")
    plt.tight_layout()
    plt.savefig("top_bottom_students.png", dpi=150)
    plt.close()
    
    print("✓ Charts generated: attendance_distribution.png, status_pie_chart.png, top_bottom_students.png")

def main():
    print("\n🎓 Welcome to Student Attendance Management System")
    print("   Domain: Education | Dataset: 40 Students × 30 Days\n")
    
    # Load data
    df = load_data()
    
    # Calculate attendance
    df = calculate_attendance(df, threshold=75)
    
    # Generate summary
    summary, defaulters = generate_summary(df)
    
    # Print reports
    print_report(df, summary, defaulters)
    
    # Save reports
    save_reports(df, defaulters)
    
    # Generate charts
    generate_charts(df)
    
    print("\n✅ System execution completed successfully!")
    print("   Check the generated CSV reports and PNG charts.")

if __name__ == "__main__":
    main()
