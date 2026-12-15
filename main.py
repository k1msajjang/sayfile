"""
def error handler (func error return):
 for each error in func error return:
  if error == global:
   can other program run with this? if not and that means the SayFile(My project) program HAS to stop here, then
   exit the program while giving user a message
   else if other program could run even incomplete:
    run those program and as is. Let user know about the incompleteness etc
  elif error == individual:
   can other program run with this? if not and that means the SayFile(My project) program HAS to stop here, then
      exit the program while giving user a message
      else if other program could run even incomplete:
       run those program and as is. Let user know about the incompleteness etc

       BATCH 2 


"""

from scanner import scan_files
from classifier import sorted_file
from comparer import find_duplicates
from planner import generate_plan
from preview import make_preview
from executor import execute_plan
from reporter import report_process
from pathlib import Path
import sys


keys = ("images", "videos", "documents", "code", "audio", "others")

def get_preference(existing_prefs=None, cus_des=True, duplicates=True):
    if existing_prefs:
        custom_destinations = existing_prefs["custom_destinations"].copy()
        duplicate_handling = existing_prefs["duplicate_handling"]
    else:
        custom_destinations = dict.fromkeys(keys)
        duplicate_handling = "keep"

    if duplicates:
        while True:
            duplicate_handling = input("What do you want to do with duplicates? (Delete, Quarantine or Keep): ").lower().strip()
            if duplicate_handling not in ("delete", "quarantine", "keep"):
                print("Please provide a valid duplicate handling preference.")
                continue
            break

    if cus_des:
        for key in custom_destinations:
            while True:
                print(f"THIS IS OPTIONAL. IF YOU DON'T PROVIDE A DESTINATION, THE PROGRAM WILL ASSIGN {key} FILES TO A DEFAULT DESTINATION.")
                user_destination = input(f"Please provide a destination (PATH) for {key} files: ").strip().strip('"').strip("'")
                if not user_destination:
                    print("No destination provided. The program will use the default destination.")
                    break
                user_destination = Path(user_destination)
                if user_destination.exists() and not user_destination.is_dir():
                    print("The destination exists but is not a directory.")
                    continue
                custom_destinations[key] = user_destination
                break

    return {"custom_destinations": custom_destinations, "duplicate_handling": duplicate_handling}


def get_path():
    while True:
        path = input("Please provide your chosen Path : ").strip().strip('"').strip("'")
        if not path:
            print("Path cannot be empty. Please provide a valid path.")
            continue
        path = Path(path)
        if not path.is_dir():
            print("Path does not point to a valid directory.")
            continue
        return path


user_preference = get_preference()
user_path = get_path()

scanner_data = scan_files(user_path)
scanned_files = scanner_data["successful_execution"]

if scanner_data["errors"]:
    for error in scanner_data["errors"]:
        print(error["message"])

if not scanned_files:
    sys.exit("No files to operate.")

sorted_data = sorted_file(scanned_files)
for error in sorted_data["errors"]:
    print(error["message"])
sorted_files = sorted_data["sorted files"]

duplicated_data = find_duplicates(scanned_files)
for error in duplicated_data["errors"]:
    print(error["message"])
duplicated_files = duplicated_data["duplicates"]

while True:
    plan_data = generate_plan(user_path,sorted_files,user_preference,duplicated_files)
    if plan_data["errors"]:
        for error in plan_data["errors"]:
            print(error["message"])
            sys.exit("Could not generate a valid plan.")
    operation = plan_data["operation_files"]
    preview_data = make_preview(operation)

    if preview_data["Error"]:
        for error in preview_data["Error"]:
            print(error["message"])
        sys.exit("Preview failed. Cannot proceed with execution.")

    while True:
        user_agreement = input("Do you agree with this plan?").lower().strip()
        if user_agreement in ['yes','y','ya']:
            break
        elif user_agreement in ['no','n','nah']:
            user_changes = input("What changes do you wish to make? (duplicate / destination / both) : ").lower().strip()
            words = user_changes.split()
            run_all = any(w in words for w in ("both", "all"))
            change_dup = run_all or any(w in user_changes for w in ("dup", "duplicate"))
            change_des = run_all or any(w in user_changes for w in ("des", "destination", "path"))

            if run_all:
                user_preference = get_preference(user_preference)
                break
            elif change_dup:
                user_preference = get_preference(user_preference, cus_des=False)
                break
            elif change_des:
                user_preference = get_preference(user_preference, duplicates=False)
                break
            else:
                print("Invalid answer. Please provide a valid answer.")
        else:
            print("Invalid answer. Please provide a valid answer of Yes or No.")

    if user_agreement in ['yes','y','ya']:
        break


def user_report(report):
    if not report["success_messages"] and not report["error_messages"]:
        print("No operations were performed.")
        return
    if report["success_messages"]:
        print("\n--- Successful Operations ---")
        for message in report["success_messages"]:
            print(message)
    if report["error_messages"]:
        print("\n--- Failed Operations ---")
        for message in report["error_messages"]:
            print(message)


def dev_report(report):
    if not report["raw_results"] and not report["raw_errors"]:
        print("No operations were performed.")
        return
    if report["raw_results"]:
        print("\n--- Successful Operations ---")
        for message in report["raw_results"]:
            print(message)
    if report["raw_errors"]:
        print("\n--- Failed Operations ---")
        for message in report["raw_errors"]:
            print(message)


exe_result = execute_plan(operation)
report_data = report_process(exe_result)
user_report(report_data)
dev_report(report_data)