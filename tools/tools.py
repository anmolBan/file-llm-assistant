import os
from pathlib import Path
from datetime import datetime

def read_file(filepath: str) -> dict:
    try:
        path = Path(filepath)

        if not path.exists():
            return {"error": "File does not exist"}

        content = path.read_text(encoding="utf-8")

        metadata = {
            "name": path.name,
            "size": path.stat().st_size,
            "modified": datetime.fromtimestamp(path.stat().st_mtime).isoformat()
        }

        return {
            "content": content,
            "metadata": metadata
        }

    except Exception as e:
        return {"error": str(e)}


def list_files(directory: str, extension: str = None) -> list:
    try:
        path = Path(directory)

        if not path.exists():
            return []

        files = []

        for file in path.iterdir():
            if file.is_file():

                if extension and file.suffix != extension:
                    continue

                files.append({
                    "name": file.name,
                    "path": str(file),
                    "size": file.stat().st_size,
                    "modified": datetime.fromtimestamp(file.stat().st_mtime).isoformat()
                })

        return files

    except Exception as e:
        return [{"error": str(e)}]


def write_file(filepath: str, content: str) -> dict:
    try:
        path = Path(filepath)

        if not path.parent.exists():
            path.parent.mkdir(parents=True, exist_ok=True)

        path.write_text(content, encoding="utf-8")

        return {
            "success": True,
            "path": str(path)
        }

    except Exception as e:
        return {"error": str(e)}


def search_in_file(filepath: str, keyword: str) -> dict:
    try:
        path = Path(filepath)

        if not path.exists():
            return {"error": "File not found"}

        content = path.read_text(encoding="utf-8")
        lines = content.split("\n")

        results = []

        for i, line in enumerate(lines):
            if keyword.lower() in line.lower():

                start = max(0, i - 2)
                end = min(len(lines), i + 3)

                context = "\n".join(lines[start:end])

                results.append({
                    "line_number": i + 1,
                    "context": context
                })

        return {"matches": results}

    except Exception as e:
        return {"error": str(e)}