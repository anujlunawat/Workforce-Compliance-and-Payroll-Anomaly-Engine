# report_generator.py
# Generates CSV & TXT reports from violations detected by rule_engine.py

import pandas as pd
import os
from datetime import datetime
from rule_engine import run_rule_engine


def generate_csv_report(df, out_path="compliance_report.csv"):
    df.to_csv(out_path, index=False)
    print(f"CSV Report saved to: {out_path}")


def generate_txt_summary(df, out_path="compliance_summary.txt"):
    with open(out_path, "w") as f:
        f.write("WORKFORCE COMPLIANCE SUMMARY REPORT\n")
        f.write("===================================\n\n")

        f.write(f"Generated at: {datetime.now()}\n\n")

        # Summary metrics
        f.write(f"Total Violations: {len(df)}\n")

        sev_counts = df["severity"].value_counts()
        f.write("\nViolations by Severity:\n")
        for sev, count in sev_counts.items():
            f.write(f"  {sev}: {count}\n")

        f.write("\nDetailed Violations:\n")
        f.write("-------------------\n\n")

        for _, row in df.iterrows():
            f.write(f"Rule: {row['rule_name']} ({row['severity']})\n")
            f.write(f"Employee: {row['emp_id']} - {row['emp_name']}\n")
            f.write(f"Info: {row['info']}\n")
            f.write(f"Detected At: {row['detected_at']}\n")
            f.write("--------------------------------\n")

    print(f"TXT Summary saved to: {out_path}")


def generate_reports():
    print("\nRunning rule engine...")
    df = run_rule_engine()

    REPORT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports")
    os.makedirs(REPORT_DIR, exist_ok=True)

    # Outputs
    csv_path = os.path.join(REPORT_DIR, "compliance_report.csv")
    txt_path = os.path.join(REPORT_DIR, "compliance_summary.txt")
    
    print("\nGenerating reports...")
    generate_csv_report(df, csv_path)
    generate_txt_summary(df, txt_path)

    print("\nAll reports generated successfully!\n")
    return df


if __name__ == "__main__":
    generate_reports()
