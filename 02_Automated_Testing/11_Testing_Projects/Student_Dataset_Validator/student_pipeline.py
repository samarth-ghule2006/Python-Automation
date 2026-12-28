########################################################
# Student Dataset Validation and Processing
########################################################

import csv
import json

########################################################
# Validate and normalize individual records
########################################################

def normalize_record(record):
    name = (record.get("name") or "").strip()
    
    if not name:
        raise ValueError("Student name is required")
    
    try:
        marks = int(record.get("marks"))
        
    except (TypeError, ValueError):
        raise ValueError("Marks must be integer")
    
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")
    
    return {
        "name" : name,
        "marks" : marks
    }
    
########################################################
# Load valid records from CSV
########################################################

def load_records(file_path):
    valid_records = []
    
    rejected_records = 0
    
    with file_path.open(
        "r",
        encoding="utf-8",
        newline=""
    ) as file:
        
        reader = csv.DictReader(file)
        
        required_columns = {"name", "marks"}
        
        if not required_columns.issubset(
            reader.fieldnames or []
        ):
            
            raise ValueError("Required columns are missing")
        
        for record in reader:
            try:
                valid_records.append(
                    normalize_record(record)
                )
                
            except ValueError:
                rejected_records += 1
                
    return valid_records, rejected_records

########################################################
# Generate statistical summary
########################################################

def generate_summary(records, rejected_records):
    
    total = len(records)
    
    passed = sum(
        record["marks"] >= 40
        for record in records
    )
    
    if total > 0:
        average = round(
            sum(record["marks"] for record in records)
            / total,
            2
        )
        
    else:
        average = None
        
    return {
        "total_records": total + rejected_records,
        "valid_records": total,
        "rejected_records": rejected_records,
        "average_marks": average,
        "passed_students": passed,
        "failed_students": total - passed
    }
    
########################################################
# Save JSON report
########################################################

def write_report(report, output_path):

    output_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )
    
########################################################
# Complete data processing pipeline
########################################################

def process_dataset(input_path, output_path):

    records, rejected = load_records(input_path)

    report = generate_summary(records, rejected)

    write_report(report, output_path)

    return report