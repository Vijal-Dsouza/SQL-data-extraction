import re
import json
import sys
import os


def extract_sql_info(sql_text):
    # Extract CREATE TABLE statements
    create_tables = re.findall(r'CREATE\s+(?:OR\s+REPLACE\s+)?(?:TEMPORARY\s+)?TABLE\s+([^\s(]+)', sql_text, re.IGNORECASE)

    # Extract INSERT INTO table names
    inserts = re.findall(r'INSERT\s+INTO\s+([^\s(]+)', sql_text, re.IGNORECASE)

    # Extract UPDATE table names
    updates = re.findall(r'UPDATE\s+([^\s(]+)', sql_text, re.IGNORECASE)

    # Extract DELETE FROM table names
    deletes = re.findall(r'DELETE\s+FROM\s+([^\s(]+)', sql_text, re.IGNORECASE)

    # Extract SELECT sources (optional)
    selects = re.findall(r'SELECT\s+.*?\s+FROM\s+([^\s;]+)', sql_text, re.IGNORECASE | re.DOTALL)

    return {
        "create_tables": list(set(create_tables)),
        "insert_tables": list(set(inserts)),
        "update_tables": list(set(updates)),
        "delete_tables": list(set(deletes)),
        "select_sources": list(set(selects))
    }

def main():
    print("🚀 Script started")
    if len(sys.argv) != 2:
        print("❌ Usage: python main.py <sql_file>")
        sys.exit(1)

    sql_file = sys.argv[1]

    if not os.path.exists(sql_file):
        print(f"❌ File not found: {sql_file}")
        sys.exit(1)

    with open(sql_file, 'r', encoding='utf-8') as f:
        sql_text = f.read()

    print(f"📘 Reading from {sql_file} ...")

    extracted_info = extract_sql_info(sql_text)

    json_filename = os.path.splitext(sql_file)[0] + ".json"

    with open(json_filename, 'w', encoding='utf-8') as json_file:
        json.dump(extracted_info, json_file, indent=4)

    print(f"✅ Extracted information saved to {json_filename}")

if __name__ == "__main__":
    main()
