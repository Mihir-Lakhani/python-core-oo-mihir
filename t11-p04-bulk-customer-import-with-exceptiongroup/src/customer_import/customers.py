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
Requires Python 3.11 or newer. The function collects one error per invalid
record, raises the group, and reports it with except* in the same place.
KeyError.args[0] gives its message without extra quotes.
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
        age = record.get("age")
        if "id" not in record:
            errors.append(KeyError("record: missing id"))
        elif "age" not in record:
            errors.append(KeyError(f"id {record_id}: missing age"))
        elif type(age) is not int:
            errors.append(ValueError(f"id {record_id}: age must be int"))
        elif age < 0:
            errors.append(ValueError(f"id {record_id}: age must be >= 0"))
        else:
            imported.append(record_id)
    print("imported ids:", imported)
    try:
        if errors:
            raise ExceptionGroup("Customer import errors", errors)
    except* ValueError as group:
        print("ValueError group:", [str(error) for error in group.exceptions])
    except* KeyError as group:
        print("KeyError group:", [error.args[0] for error in group.exceptions])
    return imported


if __name__ == "__main__":
    try:
        records = json.loads(input("Customer records as a JSON list: "))
        if not isinstance(records, list):
            raise TypeError("Records must be a JSON list")
        import_customers(records)
    except (ValueError, TypeError) as error:
        print("Invalid input:", error)
