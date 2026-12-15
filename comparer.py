import hashlib
from collections import defaultdict


def find_duplicates(files):
    errors = []
    duplicates = []

    if not isinstance(files, list):
        errors.append({
            "message": "Error: Files are not of the expected object type.",
            "exception": None,
            "scope": "global",
            "affected_item": files,
            "must_stop": True
        })
        return {"duplicates": duplicates, "errors": errors}

    if not files:
        errors.append({
            "message": "Error: No files to process.",
            "exception": None,
            "scope": "global",
            "affected_item": files,
            "must_stop": True
        })
        return {"duplicates": duplicates, "errors": errors}

    group_size = defaultdict(list)
    group_hash = defaultdict(list)

    for file in files:
        try:
            group_size[file.size].append(file)
        except AttributeError as e:
            errors.append({
                "message": f"Error: {str(e)}.",
                "exception": e,
                "scope": "individual",
                "affected_item": file
            })

    for size_group in group_size.values():
        if len(size_group) < 2:
            continue
        for file in size_group:
            try:
                with open(file.path, "rb") as f:
                    file_hash = hashlib.file_digest(f, "sha256").hexdigest()
                    group_hash[file_hash].append(file)
            except (AttributeError, OSError, TypeError) as e:
                file_path = getattr(file, "path", "Unknown file")
                errors.append({
                    "message": f"An error was found from: {file_path}: {e}.",
                    "exception": e,
                    "scope": "individual",
                    "affected_item": file
                })

    for hash_group in group_hash.values():
        if len(hash_group) < 2:
            continue
        duplicates.append(hash_group)

    return {"duplicates": duplicates, "errors": errors}
