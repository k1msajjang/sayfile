from pathlib import Path

KEYS = (
    "folders_create",
    "file_delete",
    "file_quarantine",
    "file_move"
)

def generate_plan(source_folder, categorized_files, preferences, duplicated_files):
    errors = []
    notes = []
    file_operations = {key: [] for key in KEYS}

    handled_files = set()
    folders_to_create = set()

    try:
        source_folder = Path(source_folder)

        if not isinstance(categorized_files, dict):
            errors.append({
                                "message": "Categorized files must be a dictionary.",
                                "exception": None,
                                "scope": "global",
                                "affected_item": categorized_files,
                                "must_stop" : True
                            })
            return {
                "operation_files": file_operations,
                "errors": errors,
                "notes": notes
            }

        if not isinstance(preferences, dict):
            errors.append({
                                "message": "Preferences must be a dictionary.",
                                "exception": None,
                                "scope": "global",
                                "affected_item": preferences,
                                "must_stop" : True
                            })
            return {
                "operation_files": file_operations,
                "errors": errors,
                "notes": notes
            }

        if isinstance(duplicated_files, dict):
            duplicate_groups = duplicated_files.get("duplicates", [])
        else:
            duplicate_groups = duplicated_files

        duplicate_preference = preferences.get("duplicate_handling", "keep")

        if duplicate_preference not in ("keep", "delete", "quarantine"):
            errors.append({
                                "message": f"Unknown duplicate preference : {duplicate_preference}",
                                "exception": None,
                                "scope": "global",
                                "affected_item": duplicate_preference,
                                "must_stop" : True
                            })
            return {
                "operation_files": file_operations,
                "errors": errors,
                "notes": notes
            }

        quarantine_folder = source_folder / "Quarantine"

        if duplicate_groups:
            for duplicate_group in duplicate_groups:
                copies = duplicate_group[1:]

                for copy in copies:
                    file_path = Path(copy.path)

                    if duplicate_preference == "delete":
                        file_operations["file_delete"].append(file_path)
                        handled_files.add(file_path)

                    elif duplicate_preference == "quarantine":
                        destination = quarantine_folder / file_path.name
                        file_operations["file_quarantine"].append({
                            "source": file_path,
                            "destination": destination
                        })
                        handled_files.add(file_path)
        else:
            notes.append("There are no duplicate files.")

        custom_destinations = preferences.get("custom_destinations", {})

        for category, files in categorized_files.items():
            files_to_move = []

            for file in files:
                file_path = Path(file.path)

                if file_path in handled_files:
                    continue

                files_to_move.append(file)

            if not files_to_move:
                continue


            user_destination = custom_destinations.get(category)
            if user_destination:
                destination_folder = Path(user_destination)
            else:
                destination_folder = source_folder / "sorted" / category

            if not destination_folder.exists() and destination_folder not in folders_to_create:
                file_operations["folders_create"].append(destination_folder)
                folders_to_create.add(destination_folder)

            for file in files_to_move:
                file_path = Path(file.path)

                file_operations["file_move"].append({
                    "source": file_path,
                    "destination": destination_folder / file_path.name
                })
        if file_operations["file_quarantine"]:
            if not quarantine_folder.exists() and quarantine_folder not in folders_to_create:
                file_operations["folders_create"].append(quarantine_folder)
                folders_to_create.add(quarantine_folder)

    except Exception as e:
        errors.append({
                                "message": f"Generation error of : {e}",
                                "exception": e,
                                "scope": "global",
                                "affected_item": None
                            })
        file_operations = {key: [] for key in KEYS}

    return {
        "operation_files": file_operations,
        "errors": errors,
        "notes": notes
    }