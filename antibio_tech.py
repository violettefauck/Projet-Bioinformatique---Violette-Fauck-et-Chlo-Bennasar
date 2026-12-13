"""CY-Antibio-Tech: create 3 figures and 3 filtered CSV files from lab data.

The input CSV file contains bacteria counts measured in mice. Some mice
received an antibiotic, the others a placebo. The program creates:
  - 3 CSV files in the 'output' folder (the data used by each figure),
  - 3 figures in the 'images' folder:
      * fecal.png : area between the min and max values for each day,
      * cecal.png : box plot of the caecum samples at day 0,
      * ileal.png : box plot of the ileum samples at day 0.

Usage: put the CSV file in the 'input' folder, then run
    python antibio_tech.py data_real.csv
"""

# 'math' gives us the log10 function.
import math
# 'os' lets us create folders.
import os
# 'sys' gives us the arguments typed after the script name in the terminal.
import sys

# 'matplotlib.pyplot' is the library used to draw the figures.
# We rename it 'plt' to write shorter code (plt.plot, plt.title, ...).
import matplotlib.pyplot as plt


def read_csv(path):
    """Read the CSV file and return the header and the list of rows.

    The header is a list of column names, for example:
        ["experiment_ID", "mouse_ID", "treatment", ...]
    Each row is a list of strings, for example:
        ["AG6-222", "ID-017", "Antibiotic", ...]
    """
    # Open the file in read mode ("r") and get all its lines in a list.
    file = open(path, "r")
    lines = file.readlines()
    file.close()

    # The first line contains the column names.
    # strip() removes the "\n" at the end of the line,
    # split(";") cuts the line at each ";" and gives a list.
    header = lines[0].strip().split(";")

    # The other lines (from index 1 to the end) contain the data.
    rows = []
    for line in lines[1:]:
        if line.strip() != "":  # skip empty lines
            rows.append(line.strip().split(";"))
    return header, rows


def write_csv(path, header, rows):
    """Write a header and a list of rows into a CSV file.

    This is the opposite of read_csv: each list is joined with ";"
    to build one line of text.
    """
    # Open the file in write mode ("w"): the file is created or replaced.
    file = open(path, "w")
    # ";".join(["a", "b", "c"]) gives the text "a;b;c".
    file.write(";".join(header) + "\n")
    for row in rows:
        file.write(";".join(row) + "\n")
    file.close()


def fecal_figure(header, rows):
    """Filter the colon data, save it, and draw the area figure."""
    # Find the position (index) of each useful column in the header.
    # Example: header.index("treatment") gives 2 because "treatment"
    # is the 3rd column (indexes start at 0).
    i_mouse = header.index("mouse_ID")
    i_treatment = header.index("treatment")
    i_day = header.index("experimental_day")
    i_site = header.index("sample_site")
    i_counts = header.index("counts_live_bacteria_per_wet_g")

    # Step 1: filter the rows and the columns.
    # We keep only the fecal samples (site "Colon")
    # and only 4 columns: mouse, treatment, day, counts.
    data = []
    for row in rows:
        if row[i_site] == "Colon":
            data.append([row[i_mouse], row[i_treatment], row[i_day], row[i_counts]])

    # Step 2: save the filtered data in a CSV file.
    write_csv("output/fecal_data.csv",
              ["mouse_ID", "treatment", "experimental_day", "counts_live_bacteria_per_wet_g"],
              data)

    # Step 3: group the values by treatment, then by day.
    # We build a dictionary of dictionaries, for example:
    #   values = {"Antibiotic": {-7: [10.0, 9.6, ...], -3: [6.6, ...]},
    #             "Placebo":    {-7: [9.1, ...], ...}}
    # The counts are very large numbers (1.11E+10), so we use log10
    # to get small values that are easier to display (1.11E+10 -> 10.05).
    values = {}
    for row in data:
        treatment = row[1]
        day = int(row[2])                    # text "-7" -> integer -7
        count = math.log10(float(row[3]))    # text "1.11E+10" -> 10.05
        # Create the dictionary of this treatment the first time we see it.
        if treatment not in values:
            values[treatment] = {}
        # Create the list of this day the first time we see it.
        if day not in values[treatment]:
            values[treatment][day] = []
        values[treatment][day].append(count)

    # Step 4: draw the figure.
    # The dictionary gives the same color to a group in every figure.
    colors = {"Antibiotic": "red", "Placebo": "blue"}
    for treatment in values:
        # sorted() puts the days in order: -7, -3, 0, 1, 2, ...
        days = sorted(values[treatment])

        # For each day, compute the min, the max and the mean of the values.
        minimums = []
        maximums = []
        means = []
        for day in days:
            day_values = values[treatment][day]
            minimums.append(min(day_values))
            maximums.append(max(day_values))
            means.append(sum(day_values) / len(day_values))

        color = colors[treatment]
        # fill_between colors the area between the min curve and the max curve.
        # alpha=0.2 makes the color light (0 = invisible, 1 = full color).
        plt.fill_between(days, minimums, maximums, color=color, alpha=0.2, label=treatment)
        # The mean is drawn as a dashed line ("--").
        plt.plot(days, means, color=color, linestyle="--", label=treatment + " mean")

    # Titles, axis labels (with units) and legend.
    plt.title("Fecal live bacteria")
    plt.xlabel("Experimental day")
    plt.ylabel("log10(live bacteria/wet g)")
    plt.legend()  # uses the 'label' given to each curve
    # Save the figure as an image, then close it before drawing the next one.
    plt.savefig("images/fecal.png")
    plt.close()


def box_figure(header, rows, site, name):
    """Filter the data of one site at day 0, save it, and draw the box plot.

    site : name of the sample site in the CSV file ("Caecum" or "Ileum")
    name : short name used for the files and the title ("cecal" or "ileal")
    """
    # Find the position of each useful column (see fecal_figure).
    i_treatment = header.index("treatment")
    i_day = header.index("experimental_day")
    i_site = header.index("sample_site")
    i_counts = header.index("counts_live_bacteria_per_wet_g")

    # Step 1: filter the rows and the columns.
    # We keep only the wanted site, at day 0 (the day the mice are sacrificed).
    # The mouse ID is not kept: we only need the values of each group.
    data = []
    for row in rows:
        if row[i_site] == site and row[i_day] == "0":
            data.append([row[i_treatment], row[i_day], row[i_counts]])

    # Step 2: save the filtered data in a CSV file.
    # "output/" + "cecal" + "_data.csv" gives "output/cecal_data.csv".
    write_csv("output/" + name + "_data.csv",
              ["treatment", "experimental_day", "counts_live_bacteria_per_wet_g"],
              data)

    # Step 3: group the values by treatment, for example:
    #   values = {"Antibiotic": [6.06, 5.99, ...], "Placebo": [10.19, ...]}
    values = {}
    for row in data:
        treatment = row[0]
        if treatment not in values:
            values[treatment] = []
        values[treatment].append(math.log10(float(row[2])))

    # Step 4: draw one box per treatment, and every sample as a point.
    colors = {"Antibiotic": "red", "Placebo": "blue"}
    treatments = sorted(values)  # ["Antibiotic", "Placebo"]
    for i in range(len(treatments)):
        treatment = treatments[i]
        color = colors[treatment]
        position = i + 1  # first box at x = 1, second box at x = 2
        # The box shows the median, the quartiles and the min/max values.
        plt.boxplot(values[treatment], positions=[position], boxprops={"color": color})
        # Draw each sample as a point, at the same x position as its box.
        # [position] * 3 gives [position, position, position]: one x per value.
        plt.scatter([position] * len(values[treatment]), values[treatment],
                    color=color, alpha=0.5, label=treatment)

    # Write the treatment names under the boxes instead of 1 and 2.
    plt.xticks(range(1, len(treatments) + 1), treatments)
    # Titles, axis labels (with units) and legend.
    # "cecal".capitalize() gives "Cecal".
    plt.title(name.capitalize() + " live bacteria (day 0)")
    plt.xlabel("Treatment")
    plt.ylabel("log10(live bacteria/wet g)")
    plt.legend()
    plt.savefig("images/" + name + ".png")
    plt.close()


def main():
    """Read the input file and create the 3 data files and the 3 figures."""
    # sys.argv is the list of words typed in the terminal:
    # "python antibio_tech.py data_real.csv" gives
    # sys.argv = ["antibio_tech.py", "data_real.csv"]
    file_name = sys.argv[1]
    header, rows = read_csv("input/" + file_name)

    # Create the output folders (exist_ok=True: no error if they already exist).
    os.makedirs("output", exist_ok=True)
    os.makedirs("images", exist_ok=True)

    # One function call per figure.
    fecal_figure(header, rows)
    box_figure(header, rows, "Caecum", "cecal")
    box_figure(header, rows, "Ileum", "ileal")
    print("Done: see the 'output' and 'images' folders.")


# Start the program.
main()
