from pathlib import Path
import shutil

def create_folders(folders):
    errors = []
    success = []

    for folder in folders:
        if not isinstance(folder, (str, Path)) or not str(folder).strip():
            errors.append({
                                "message": "The given object is not a valid path.",
                                "exception": None,
                                "scope": "Global",
                                "affected_item": folder,
                                "must_stop" : True
                            })
            continue
        try:
            folder = Path(folder)
            folder.mkdir(parents=True, exist_ok=True)
            success.append(folder)
        except OSError as e:
            errors.append({
                                "message": f"Error: str{(e)}.",
                                "exception": e,
                                "scope": "Global",
                                "affected_item": folder
                            })

    return {"error": errors, "success": success}


def move_files(files):
    errors = []
    success = []

    for file in files:
        if not isinstance(file, dict):
            errors.append({
                                "message": "The given object is not a valid dict.",
                                "exception": None,
                                "scope": "individual",
                                "affected_item": file,
                                "must_stop" : False
                            })
            continue

        source = file.get("source")
        destination = file.get("destination")

        if not isinstance(source, (str, Path)) or not str(source).strip():
            errors.append({
                                "message": "The Source object is not a path.",
                                "exception": None,
                                "scope": "individual",
                                "affected_item": file,
                                "must_stop" : False
                            })
            continue

        if not isinstance(destination, (str, Path)) or not str(destination).strip():
            errors.append({
                                "message": "The Destination object is not a valid Path.",
                                "exception": None,
                                "scope": "individual",
                                "affected_item": file,
                                "must_stop" : False
                            })
            continue

        try:
            source = Path(source)
            destination = Path(destination)

            if destination.exists():
                errors.append({
                                "message": f"Destination '{destination}' already exists.",
                                "exception": None,
                                "scope": "individual",
                                "affected_item": file,
                                "must_stop" : False
                            })
                continue

            shutil.move(source, destination)
            success.append(file)
        except OSError as e:
            errors.append({
                                "message": f"Error : {e}",
                                "exception": e,
                                "scope": "individual",
                                "affected_item": file
                            })

    return {"error": errors, "success": success}


def delete_files(files):
    errors = []
    success = []

    for file in files:
        if not isinstance(file, (str, Path)) or not str(file).strip():
            errors.append({
                                "message": "The given object is not a valid path",
                                "exception": None,
                                "scope": "individual",
                                "affected_item": file,
                                "must_stop" : False
                            })
            continue

        try:
            file = Path(file)
            file.unlink()
            success.append(file)
        except OSError as e:
            errors.append({
                                "message": f"Error : {e}",
                                "exception": e,
                                "scope": "individual",
                                "affected_item": file
                            })

    return {"error": errors, "success": success}


def execute_plan(plan):
    if not isinstance(plan, dict):
        return {
            "folders_create": {"success": [], "error": [{"file": plan, "error": "Invalid plan: expected a dictionary."}]},
            "file_delete": {"success": [], "error": []},
            "file_quarantine": {"success": [], "error": []},
            "file_move": {"success": [], "error": []}
        }

    folders_to_create = plan.get("folders_create") or []
    files_to_move = plan.get("file_move") or []
    files_to_quarantine = plan.get("file_quarantine") or []
    files_to_delete = plan.get("file_delete") or []

    create_folders_result = create_folders(folders_to_create)
    move_files_result = move_files(files_to_move)
    quarantine_file_result = move_files(files_to_quarantine)
    delete_files_result = delete_files(files_to_delete)

    return {
        "folders_create": create_folders_result,
        "file_delete": delete_files_result,
        "file_quarantine": quarantine_file_result,
        "file_move": move_files_result
    }