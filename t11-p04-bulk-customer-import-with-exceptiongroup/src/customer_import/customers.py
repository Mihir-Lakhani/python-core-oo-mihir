"""11.4 · Bulk Customer Import with ExceptionGroup · Hard
Industry scenario: A CRM imports thousands of customer records. Users want one report
listing every problem, grouped by type, instead of failing on the first bad record.
Task: Validate each record, collect the errors and raise one ExceptionGroup at the end. Handle
them with except* clauses for ValueError and KeyError. Requires Python 3.11 or newer.
Sample Input:
records = [{'id': 1, 'age': 30}, {'id': 2, 'age': -5},
         {'id': 3}, {'id': 4, 'age': 'x'}]
 import_customers(records)
Sample Output:
imported ids: [1]
 ValueError group: ['id 2: age must be >= 0', 'id 4: age must be int']
 KeyError group:   ['id 3: missing age']
Industry skill learned: Aggregating failures with ExceptionGroup and except* for batch jobs.

Solution notes:
Requires Python 3.11 or newer. Each invalid record contributes one error.
KeyError.args[0] gives its message without the extra quotes added by str().
"""

import json


def import_customers(records):
    imported = []
    errors: list[Exception] = []
    for record in records:
        if not isinstance(record, dict):
            errors.append(ValueError("record must be a dictionary"))
            continue
        record_id = record.get("id", "?")
        if "id" not in record:
            errors.append(KeyError("record: missing id"))
        elif "age" not in record:
            errors.append(KeyError(f"id {record_id}: missing age"))
        elif type(record["age"]) is not int:
            errors.append(ValueError(f"id {record_id}: age must be int"))
        elif record["age"] < 0:
            errors.append(ValueError(f"id {record_id}: age must be >= 0"))
        else:
            imported.append(record_id)
    print("imported ids:", imported)
    if errors:
        raise ExceptionGroup("Customer import errors", errors)
    return imported


if __name__ == "__main__":
    try:
        records = json.loads(input("Customer records as a JSON list: "))
        if not isinstance(records, list):
            raise TypeError("Records must be a JSON list")
    except (ValueError, TypeError) as error:
        print("Invalid input:", error)
    else:
        try:
            import_customers(records)
        except* ValueError as group:
            print("ValueError group:", [str(error) for error in group.exceptions])
        except* KeyError as group:
            print("KeyError group:", [error.args[0] for error in group.exceptions])
