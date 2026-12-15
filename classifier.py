from scanner import FileInfo
from types import MappingProxyType

raw_keys = ["images", "videos", "documents", "code", "audio", "others"]
raw_dict = {
    ".jpg": "images", ".jpeg": "images", ".png": "images", ".gif": "images",
    ".bmp": "images", ".webp": "images", ".svg": "images", ".ico": "images",
    ".tiff": "images", ".tif": "images",
    ".mp4": "videos", ".mkv": "videos", ".mov": "videos", ".avi": "videos",
    ".wmv": "videos", ".flv": "videos", ".webm": "videos",
    ".pdf": "documents", ".doc": "documents", ".docx": "documents", ".txt": "documents",
    ".rtf": "documents", ".odt": "documents", ".xls": "documents", ".xlsx": "documents",
    ".csv": "documents", ".ppt": "documents", ".pptx": "documents", ".ods": "documents",
    ".odp": "documents",
    ".py": "code", ".js": "code", ".html": "code", ".css": "code", ".java": "code",
    ".cpp": "code", ".c": "code", ".h": "code", ".php": "code", ".json": "code",
    ".xml": "code", ".sql": "code", ".sh": "code", ".ts": "code",
    ".mp3": "audio", ".wav": "audio", ".flac": "audio", ".aac": "audio", ".ogg": "audio",
    ".wma": "audio", ".m4a": "audio", ".mid": "audio", ".midi": "audio"
}
ext_map = MappingProxyType(raw_dict)
keys = tuple(raw_keys)


def sorted_file(files):
    errors = []
    success = []
    file_sorted = {k: [] for k in keys}

    if not isinstance(files, list):
        errors.append({
            "message": "Files is not the expected type of list.",
            "exception": None,
            "scope": "global",
            "affected_item": files,
            "must_stop": True
        })
        return {"errors": errors, "success": success, "sorted files": file_sorted}

    if not files:
        errors.append({
            "message": "No files to process.",
            "exception": None,
            "scope": "global",
            "affected_item": None,
            "must_stop": True
        })
        return {"errors": errors, "success": success, "sorted files": file_sorted}

    for file in files:
        try:
            if not isinstance(file, FileInfo):
                errors.append({
                    "message": "The file was not an object of the expected FileInfo object.",
                    "exception": None,
                    "scope": "individual",
                    "affected_item": file,
                    "must_stop": False
                })
                continue
            if not isinstance(file.extension, str):
                errors.append({
                    "message": "The file is not of the expected extension.",
                    "exception": None,
                    "scope": "individual",
                    "affected_item": file,
                    "must_stop": False
                })
                continue
            category = ext_map.get(file.extension.lower(), "others")
            file_sorted[category].append(file)
            success.append("The file was successfully classified.")
        except (AttributeError, TypeError) as e:
            errors.append({
                "message": f"Error: {str(e)}.",
                "exception": e,
                "scope": "individual",
                "affected_item": file
            })

    return {"errors": errors, "success": success, "sorted files": file_sorted}
