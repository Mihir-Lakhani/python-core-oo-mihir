"""9.3 · Report Exporters Using ABC and a Factory · Hard
Industry scenario: A reporting service exports the same data as CSV, JSON or HTML
depending on what the client asks for. New formats are requested every quarter.
Task: Define abstract Exporter with export(rows) -> str, and implementations CsvExporter,
JsonExporter, HtmlExporter. Write get_exporter(extension) that returns the right object; unsupported
extensions raise UnsupportedFormatError. Instantiating Exporter itself must fail.
Sample Input:
rows = [{'id': 1, 'name': 'Asha'}, {'id': 2, 'name': 'Ravi'}]
 get_exporter('csv').export(rows)
 get_exporter('json').export(rows)
 get_exporter('pdf')
Sample Output:
id,name
 1,Asha
 2,Ravi
 [{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]
 UnsupportedFormatError: 'pdf' is not supported. Use: csv, json, html
Industry skill learned: Abstract base classes, factories and extensible output formats.
"""

import csv
import json
from abc import ABC, abstractmethod
from html import escape
from io import StringIO


class UnsupportedFormatError(ValueError):
    """Raised when the exporter factory does not support a format."""


def headers_for(rows: list[dict[str, object]]) -> list[str]:
    """Keep column names in their first-appearance order across all rows."""
    headers: list[str] = []
    for row in rows:
        for key in row:
            if key not in headers:
                headers.append(key)
    return headers


class Exporter(ABC):
    """Abstract interface for a report serialization format."""

    @abstractmethod
    def export(self, rows: list[dict[str, object]]) -> str:
        raise NotImplementedError


class CsvExporter(Exporter):
    def export(self, rows: list[dict[str, object]]) -> str:
        if not rows:
            return ""
        output = StringIO(newline="")
        writer = csv.DictWriter(
            output, fieldnames=headers_for(rows), lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)
        return output.getvalue()


class JsonExporter(Exporter):
    def export(self, rows: list[dict[str, object]]) -> str:
        return json.dumps(rows, ensure_ascii=False)


class HtmlExporter(Exporter):
    def export(self, rows: list[dict[str, object]]) -> str:
        if not rows:
            return "<table></table>"
        headers = headers_for(rows)
        heading = "".join(f"<th>{escape(key)}</th>" for key in headers)
        body = []
        for row in rows:
            cells = "".join(
                f"<td>{escape(str(row.get(key, '')))}</td>" for key in headers
            )
            body.append("<tr>" + cells + "</tr>")
        return (
            "<table><thead><tr>"
            + heading
            + "</tr></thead><tbody>"
            + "".join(body)
            + "</tbody></table>"
        )


def get_exporter(extension: str) -> Exporter:
    """Return an exporter without exposing construction details to callers."""
    exporters: dict[str, type[Exporter]] = {
        "csv": CsvExporter,
        "json": JsonExporter,
        "html": HtmlExporter,
    }
    key = extension.lower().lstrip(".")
    if key not in exporters:
        raise UnsupportedFormatError(
            f"'{extension}' is not supported. Use: csv, json, html"
        )
    return exporters[key]()


def main() -> None:
    """Read JSON records and choose their output format."""
    try:
        extension = input("Format (csv/json/html): ").strip()
        rows = json.loads(input("Rows as a JSON list of objects: "))
        if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
            raise ValueError("Rows must be a JSON list of objects")
        output = get_exporter(extension).export(rows)
        print(output, end="" if output.endswith("\n") else "\n")
    except (ValueError, TypeError) as error:
        print(type(error).__name__ + ":", error)


if __name__ == "__main__":
    main()
