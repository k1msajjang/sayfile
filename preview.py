def make_preview(plan):
    errors = []
    notes = []

    try:
        if any(plan.values()):
            if plan.get("folders_create"):
                for folder in plan["folders_create"]:
                    print(f"Folders to create: {folder}")
            else:
                notes.append("No folders to create.")

            if plan.get("file_move"):
                for file in plan["file_move"]:
                    print(f"Files to move: {file['source'].name} from {file['source']} to {file['destination']}")
            else:
                notes.append("No files to move.")

            if plan.get("file_delete"):
                for filed in plan["file_delete"]:
                    print(f"Files to delete: {filed.name}")
            else:
                notes.append("No files to delete.")

            if plan.get("file_quarantine"):
                for fileq in plan["file_quarantine"]:
                    print(f"Files to quarantine: {fileq['source'].name} from {fileq['source']} to {fileq['destination']}")
            else:
                notes.append("No files to quarantine.")
        else:
            notes.append("There is no plan to generate.")

    except Exception as e:
        errors.append({
                                "message": f"There is an error of {e} in the process of previewing the operation plan.",
                                "exception": e,
                                "scope": "global",
                                "affected_item": None
                            })

    return {"Error": errors, "Notes": notes}