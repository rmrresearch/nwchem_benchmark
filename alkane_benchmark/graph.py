import os
import re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

here = os.path.dirname(os.path.abspath(__file__))
output_dir = os.path.join(here, "output_files")
graph_dir = os.path.join(here, "graphs")
os.makedirs(graph_dir, exist_ok=True)

COLORS = {
    "MP2/aug-cc-pVTZ": "red",
    "MP2/aug-cc-pVDZ": "darkred",
    "HF/aug-cc-pVTZ": "green",
    "HF/aug-cc-pVDZ": "darkgreen",
    "B3LYP/aug-cc-pVTZ": "orange",
    "B3LYP/aug-cc-pVDZ": "darkorange",
}
BASIS = {"dz": "aug-cc-pVDZ", "tz": "aug-cc-pVTZ"}


def find(pattern, text):
    match = re.search(pattern, text)
    return float(match.group(1)) if match else None


for nodes in ["1_node", "2_nodes"]:
    data = {label: [] for label in COLORS}
    for folder, _, files in os.walk(os.path.join(output_dir, nodes)):
        for name in files:
            _, cpus, method, basis, _ = name.split("_")
            text = open(os.path.join(folder, name)).read()
            wall = find(r"Total times\s+cpu:\s+[\d.]+s\s+wall:\s+([\d.]+)s", text)
            if wall is not None:
                data[f"{method.upper()}/{BASIS[basis]}"].append((int(cpus), wall))
            if method == "mp2":
                hf = find(r"Time for solution =\s+([\d.]+)s", text)
                if hf is not None:
                    data[f"HF/{BASIS[basis]}"].append((int(cpus), hf))

    plt.figure()
    for label, points in data.items():
        if points:
            x, y = zip(*sorted(points))
            plt.plot(x, y, "o-", color=COLORS[label], label=label, clip_on=False)
    plt.xscale("log", base=2)
    plt.xlim(1, 128)
    plt.xlabel("CPU cores")
    plt.ylabel("Wall time (s)")
    plt.title(nodes.replace("_", " "))
    plt.grid(True)
    plt.legend(loc="upper left", bbox_to_anchor=(1, 1))
    plt.savefig(os.path.join(graph_dir, f"{nodes}.png"), dpi=150, bbox_inches="tight")
