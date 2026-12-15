"""
scan_files(path)
FileInfo:
name
size
path
extension
make an empty list named Files
for every files in path:
if item is a file:
get its size
make them into an FileInfo object
insert into Files
return Files
"""
from dataclasses import dataclass
from pathlib import Path
import os
@dataclass(frozen=True)
class FileInfo:
    name : str
    path : Path
    size : int
    extension : str

def scan_files(user_path):
    errors = []
    files = []
    if isinstance(user_path, str) and not user_path.strip():
        errors.append({
                                "message": "Input path cannot be empty.",
                                "exception": None,
                                "scope": "global",
                                "affected_item": user_path or None,
                                "must_stop": True
                            })
        return {"successful_execution" : files, "errors" : errors}
    try:
        user_path = Path(user_path)
    except (TypeError,ValueError):
        errors.append({
                                "message": "The given input cannot be converted into a Path object.",
                                "exception": None,
                                "scope": "global",
                                "affected_item": user_path,
                                "must_stop" : True
                            })
        return {"successful_execution" : files, "errors" : errors}
    
    try :
        if not user_path.is_dir():
            errors.append({
                                "message": "The given path does not point to a valid Directory.",
                                "exception": None,
                                "scope": "global",
                                "affected_item": user_path,
                                "must_stop" : False
                            })
            return {"successful_execution" : files, "errors" : errors}
        
        for file in user_path.iterdir():
            if file.is_dir():
                continue
            if not file.is_file() :
                errors.append({
                                "message": "File not found.",
                                "exception": None,
                                "scope": "in dividual",
                                "affected_item": file,
                                "must_stop" : False
                            })
                continue
            try:
                file_size = file.stat().st_size
                file_obj = FileInfo(file.name, file, file_size, file.suffix)
                files.append(file_obj)
            except OSError as e:
                errors.append({
                                "message": f"An error occured. {e}",
                                "exception": e,
                                "scope": "individual",
                                "affected_item": file
                            })
    except OSError as e:
        errors.append({
                                "message": f"An error occured. {e}",
                                "exception": e,
                                "scope": "Individual",
                                "affected_item": None
                            })
    return {"successful_execution" : files, "errors" : errors, "user path" : user_path}