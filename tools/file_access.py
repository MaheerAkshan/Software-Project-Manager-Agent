from pathlib import Path

def read_file(path: str):

    return {
        "content": Path(path).read_text()
    }


def write_file(path: str, content: str):

    Path(path).write_text(content)

    return {
        "status": "saved"
    }


def create_python_file(path: str, code: str):

    file = Path(path)

    file.parent.mkdir(parents=True, exist_ok=True)

    file.write_text(code)

    return {
        "status": "created"
    }