"""
sorted_file(files)
make an empty dictionary called file_sorted with image, video, document, code, music (and more) as it's keys
for each file in files:
if file extension : jpg, jpeg (etc) 
insert file into file_sorted image key
elif file extension : mp4, mov (etc)
insert file into file_sorted video key
elif (repeat)
return file_sorted
"""
from scanner import FileInfo
from types import MappingProxyType
raw_keys = ["images","videos","documents","code","audio","others"]
raw_dict ={
    # Images
    ".jpg": "images",
    ".jpeg": "images",
    ".png": "images",
    ".gif": "images",
    ".bmp": "images",
    ".webp": "images",
    ".svg": "images",
    ".ico": "images",
    ".tiff": "images",
    ".tif": "images",

    # Videos
    ".mp4": "videos",
    ".mkv": "videos",
    ".mov": "videos",
    ".avi": "videos",
    ".wmv": "videos",
    ".flv": "videos",
    ".webm": "videos",

    # Documents
    ".pdf": "documents",
    ".doc": "documents",
    ".docx": "documents",
    ".txt": "documents",
    ".rtf": "documents",
    ".odt": "documents",
    ".xls": "documents",
    ".xlsx": "documents",
    ".csv": "documents",
    ".ppt": "documents",
    ".pptx": "documents",
    ".ods": "documents",
    ".odp": "documents",

    # Code
    ".py": "code",
    ".js": "code",
    ".html": "code",
    ".css": "code",
    ".java": "code",
    ".cpp": "code",
    ".c": "code",
    ".h": "code",
    ".php": "code",
    ".json": "code",
    ".xml": "code",
    ".sql": "code",
    ".sh": "code",
    ".ts": "code",

    # Audio
    ".mp3": "audio",
    ".wav": "audio",
    ".flac": "audio",
    ".aac": "audio",
    ".ogg": "audio",
    ".wma": "audio",
    ".m4a": "audio",
    ".mid": "audio",
    ".midi": "audio",
}
ext_map = MappingProxyType(raw_dict)
keys = tuple(raw_keys)
def sorted_file(files):
    errors = []
    success = []
    file_sorted={k: [] for k in keys}
    try:
        if not files:
            errors.append({
        "message": "No files to process.",
        "exception": None,
        "scope": "global",
        "affected_item": None,
        "must_stop" : True
    })
            return{"errors":errors,"success":success, "sorted files":file_sorted}
        if not isinstance(files,list):
            errors.append({
        "message": "Files is not the expected type of list.",
        "exception": None,
        "scope": "global",
        "affected_item": files,
        "must_stop":True
    })
            return{"errors":errors,"success":success, "sorted files":file_sorted}
        for file in files:
            try:
                if not isinstance (file, FileInfo):
                    errors.append({
        "message": "The file was not an object of the expected FileInfo object.",
        "exception": None,
        "scope": "individual",
        "affected_item": file,
        "must_stop" : False
    })
                    continue
                if type(file.extension) is str:
                    ext = file.extension.lower()
                else:
                    errors.append({
        "message": "The file is not of the expected extension.",
        "scope": "individual",
        "exception": None,
        "affected_item": file,
        "must_stop" : False
    })
                    continue
                category = ext_map.get(ext, "others")
                file_sorted[category].append(file)
                success.append("The files was successfully classified.")
            except (AttributeError,TypeError) as e:
                errors.append({
        "message": f"Error : {str({e})}.",
        "exception": e,
        "scope": "individual",
        "affected_item": file
    }
    ) 
    except Exception as e:
        errors.append({
        "message": f"Error : {str(e)}.",
        "exception": e,
        "scope": "global",
        "affected_item": file
    })

        
    return {
    "errors": errors,
    "success": success,
    "sorted files": file_sorted
}
