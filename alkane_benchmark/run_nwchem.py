import subprocess
import os
import sys


def run_nwchem(input):
    ntasks = os.environ.get("SLURM_NTASKS", "1")
    command = ["srun", "-n", ntasks, "nwchem", input]
    result = subprocess.run(command, capture_output= True, text=True)
    result_str = result.stdout

    return result_str


def write_output(output, result_str):
    with open(output, 'w') as file:
        file.write(result_str)


def find_input(input_dir, filename):
    matches = []
    for folder, _, files in os.walk(input_dir):
        if filename in files:
            matches.append(os.path.join(folder, filename))

    if not matches:
        sys.exit(f"Input file '{filename}' not found under {input_dir}")
    if len(matches) > 1:
        sys.exit(f"Input file '{filename}' found in multiple places: {matches}")
    return matches[0]


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python run_nwchem.py <input_filename>")

    # Base paths on this script's folder, since the job runs from alkane_benchmark/<jobid>/
    alkane_dir = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.path.join(alkane_dir, 'input_files')
    output_dir = os.path.join(alkane_dir, 'output_files')

    input_file = find_input(input_dir, os.path.basename(sys.argv[1]))

    # Mirror the input's subfolder (e.g. 1_node/1_cpu) under output_files
    relative_path = os.path.relpath(input_file, input_dir)
    output_file = os.path.join(output_dir, relative_path)
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    result_str = run_nwchem(input_file)
    write_output(output_file, result_str)


if __name__ == '__main__':
    main()