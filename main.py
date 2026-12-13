# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 13:12:18 2026

@author: robin
"""

"""
CY-Antibio-Tech project.

Reads a laboratory CSV file from the 'input' folder, filters the data and
produces:
  - 3 filtered CSV files in the 'output' folder (one per figure)
  - 3 figures in the 'images' folder (fecal, cecal and ileal live bacteria)
"""

import glob
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

# Folders (relative to the folder that contains this script)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, "input")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
IMAGES_DIR = os.path.join(BASE_DIR, "images")

# Separator used in the input file and in the generated CSV files
CSV_SEPARATOR = ";"

# Column names of the input file
COL_MOUSE = "mouse_ID"
COL_TREATMENT = "treatment"
COL_DAY = "experimental_day"
COL_SITE = "sample_site"
COL_COUNTS = "counts_live_bacteria_per_wet_g"

# Sample sites as written in the input file (compared in lower case)
SITE_FECAL = "colon"
SITE_CECAL = "caecum"
SITE_ILEAL = "ileum"

# Treatment names (compared in lower case)
ANTIBIOTIC = "antibiotic"
PLACEBO = "placebo"

# Experimental day of the 21st day of life: the day when some mice are
# sacrificed and the cecal / ileal measures are made
SACRIFICE_DAY = 0

# Colors and labels shared by all figures
# (the texts displayed on the figures are in French, the code stays in English)
COLORS = {ANTIBIOTIC: "red", PLACEBO: "blue"}
LABELS = {ANTIBIOTIC: "Antibiotique", PLACEBO: "Placebo"}

# Label of the y axis (the counts of the input file are plotted as log10)
Y_LABEL = "log10(bactéries vivantes/g de matière humide)"


# ---------------------------------------------------------------------------
# Data loading and filtering
# ---------------------------------------------------------------------------

def find_input_file():
    """Return the path of the first CSV file found in the input folder."""
    files = sorted(glob.glob(os.path.join(INPUT_DIR, "*.csv")))
    if not files:
        raise FileNotFoundError("No CSV file found in " + INPUT_DIR)
    return files[0]


def load_data(path):
    """Read the laboratory CSV file and clean the text columns."""
    data = pd.read_csv(path, sep=CSV_SEPARATOR)
    data.columns = [name.strip() for name in data.columns]
    data[COL_TREATMENT] = data[COL_TREATMENT].str.strip()
    data[COL_SITE] = data[COL_SITE].str.strip()
    # Rows without a measure, or with a measure <= 0, cannot be plotted
    # on a log10 scale
    data = data.dropna(subset=[COL_COUNTS])
    return data[data[COL_COUNTS] > 0]


def select_site(data, site):
    """Keep only the rows measured at the given sample site."""
    mask = data[COL_SITE].str.lower() == site
    return data[mask]


def select_treatment(data, treatment):
    """Keep only the rows of the given treatment group."""
    mask = data[COL_TREATMENT].str.lower() == treatment
    return data[mask]


def build_fecal_data(data):
    """Fecal data: one curve per mouse (mouse, treatment, day, counts)."""
    fecal = select_site(data, SITE_FECAL)
    fecal = fecal[[COL_MOUSE, COL_TREATMENT, COL_DAY, COL_COUNTS]]
    fecal = fecal.sort_values([COL_TREATMENT, COL_MOUSE, COL_DAY])
    return fecal.reset_index(drop=True)


def build_box_data(data, site):
    """Box plot data: only the sacrifice day, no mouse id (treatment, counts)."""
    site_data = select_site(data, site)
    site_data = site_data[site_data[COL_DAY] == SACRIFICE_DAY]
    site_data = site_data[[COL_TREATMENT, COL_COUNTS]]
    site_data = site_data.sort_values(COL_TREATMENT)
    return site_data.reset_index(drop=True)


# ---------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------

def plot_fecal(fecal, image_path):
    """Plot the area between the min and max curves of each group + the mean."""
    fig, ax = plt.subplots(figsize=(8, 5))

    for treatment in (ANTIBIOTIC, PLACEBO):
        group = select_treatment(fecal, treatment)
        if group.empty:
            continue
        # Min, max and mean (of the log10 values) of the group for each day
        log_counts = np.log10(group[COL_COUNTS])
        stats = log_counts.groupby(group[COL_DAY]).agg(["min", "max", "mean"])
        ax.fill_between(stats.index, stats["min"], stats["max"],
                        color=COLORS[treatment], alpha=0.2)
        ax.plot(stats.index, stats["mean"], color=COLORS[treatment],
                linestyle="--", linewidth=1.5, label=LABELS[treatment])

    ax.set_title("Bactéries vivantes fécales")
    ax.set_xlabel("Jour de rinçage")
    ax.set_ylabel(Y_LABEL)
    ax.grid(True, linestyle="--", color="gray", alpha=0.7)
    ax.legend(loc="center right")
    fig.savefig(image_path, dpi=150, bbox_inches="tight")
    plt.show()
    plt.close(fig)


def plot_box(box_data, title, image_path):
    """Plot one box per treatment group with every sample shown as a point."""
    fig, ax = plt.subplots(figsize=(6, 5))
    rng = np.random.default_rng(0)  # fixed seed: same figure at each run
    positions = []
    tick_labels = []

    for position, treatment in enumerate((PLACEBO, ANTIBIOTIC), start=1):
        counts = select_treatment(box_data, treatment)[COL_COUNTS]
        if counts.empty:
            continue
        values = np.log10(counts)
        box = ax.boxplot(values, positions=[position], widths=0.5,
                         patch_artist=True, showfliers=False)
        box["boxes"][0].set_facecolor(COLORS[treatment])
        box["boxes"][0].set_alpha(0.3)
        box["medians"][0].set_color("black")
        # Every sample is displayed, slightly shifted so points do not overlap
        shift = rng.uniform(-0.1, 0.1, len(values))
        ax.scatter(position + shift, values, color=COLORS[treatment],
                   alpha=0.6, label=LABELS[treatment])
        positions.append(position)
        tick_labels.append(LABELS[treatment])

    ax.set_xticks(positions)
    ax.set_xticklabels(tick_labels)
    ax.set_title(title)
    ax.set_xlabel("Traitement")
    ax.set_ylabel(Y_LABEL)
    ax.grid(True, linestyle="--", color="gray", alpha=0.7)
    ax.legend(loc="upper left")
    fig.savefig(image_path, dpi=150, bbox_inches="tight")
    plt.show()
    plt.close(fig)


# ---------------------------------------------------------------------------
# Main program
# ---------------------------------------------------------------------------

def main():
    """Load the data, write the 3 filtered CSV files and the 3 figures."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(IMAGES_DIR, exist_ok=True)

    input_path = find_input_file()
    print("Fichier d'entrée :", input_path)
    data = load_data(input_path)

    # Fecal data and figure
    fecal = build_fecal_data(data)
    fecal.to_csv(os.path.join(OUTPUT_DIR, "fecal_data.csv"),
                 sep=CSV_SEPARATOR, index=False)
    plot_fecal(fecal, os.path.join(IMAGES_DIR, "fecal.png"))

    # Cecal data and figure
    cecal = build_box_data(data, SITE_CECAL)
    cecal.to_csv(os.path.join(OUTPUT_DIR, "cecal_data.csv"),
                 sep=CSV_SEPARATOR, index=False)
    plot_box(cecal, "Bactéries vivantes cécales",
             os.path.join(IMAGES_DIR, "cecal.png"))

    # Ileal data and figure
    ileal = build_box_data(data, SITE_ILEAL)
    ileal.to_csv(os.path.join(OUTPUT_DIR, "ileal_data.csv"),
                 sep=CSV_SEPARATOR, index=False)
    plot_box(ileal, "Bactéries vivantes iléales",
             os.path.join(IMAGES_DIR, "ileal.png"))

    print("Terminé : 3 fichiers CSV dans 'output', 3 graphiques dans 'images'.")


if __name__ == "__main__":
    main()