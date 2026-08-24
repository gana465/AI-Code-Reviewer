from datetime import datetime
import os

def generate_report(filename, language, review):

    report = f"""
AI CODE REVIEW REPORT
==============================

File Name : {filename}
Language  : {language}
Generated : {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

==============================

{review}
"""

    if not os.path.exists("reports"):
        os.makedirs("reports")

    report_name = f"reports/{filename}_review.txt"

    with open(report_name, "w", encoding="utf-8") as file:
        file.write(report)

    return report