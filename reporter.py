def report_process(execution_results):
    success_messages = []
    error_messages = []
    raw_results = []
    raw_errors = []

    for operation, results in execution_results.items():
        for success in results["success"]:
            raw_results.append(success)

            if operation == "folders_create":
                message = f"Successfully created folder: {success}"
            elif operation == "file_move":
                message = f"Successfully moved {success['source'].name} to {success['destination']}"
            elif operation == "file_quarantine":
                message = f"Successfully quarantined {success['source'].name}"
            elif operation == "file_delete":
                message = f"Successfully deleted {success.name}"
            else:
                message = f"Successfully completed operation: {success}"

            success_messages.append(message)

        for error in results["error"]:
          raw_errors.append(error)
          error_messages.append(error["message"])

          
    return {
        "success_messages": success_messages,
        "error_messages": error_messages,
        "raw_results": raw_results,
        "raw_errors": raw_errors
    }