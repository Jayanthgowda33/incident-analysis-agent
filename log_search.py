def search_logs(file_path, keyword):
    results = []
    with open(file_path, "r") as f:
        for i, line in enumerate(f.readlines(), start=1):
            if keyword.lower() in line.lower():
                results.append((i, line.strip()))
    return results