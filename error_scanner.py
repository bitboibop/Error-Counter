def scan_log(input_file, output_file):
    error_flags = ["ERROR", "FATAL", "CRITICAL"]
    errors = 0

    with open(input_file, "r") as infile, open(output_file, "w") as outfile:
        for line in infile:
            if any(keyword in line for keyword in error_flags):
                outfile.write(line)
                errors += 1

    print(f"Found {errors} errors. Results saved to {output_file}")

if __name__ == "__main__":
    scan_log("system.log", "report.log")