# CERN Particle Analyzer

#### Video Demo: https://youtu.be/VKljopoRtco

#### Description:

This project is a Python program designed to read and analyze particle physics data from CSV files. It is inspired by the kind of data analysis performed at research centers like CERN, where physicists study particles and their energies from experiments. The goal is to provide simple but useful tools to count particles, compute average energies, and find maximum energies for specific particles in the dataset.


### Project Overview

The program takes as input a CSV file containing particle data with two columns: `particle` and `energy`. The user is prompted to enter the particle name they want to analyze. Then, the program outputs:

- The total number of particles of that type found in the data.
- The average energy of those particles.
- The maximum energy recorded for those particles.

This kind of analysis helps physicists understand particle behavior in experiments.


### File Structure and Functionality

- **project.py** (or the main script):

  Contains the main workflow of the program, including:

  1. **Argument validation** using the `validate_args()` function to ensure the program is run with exactly one CSV filename argument, that the file exists, and has the correct extension.

  2. **Data loading** using `load_data(filename)`, which reads the CSV and returns a list of dictionaries, each with keys `"particle"` and `"energy"`.

  3. **User interaction** to input the particle name to analyze.

  4. **Data analysis functions**:
     - `count_particles(data, particle_name)`: Counts how many times the given particle appears.
     - `average_energy_of_particle(data, particle_name)`: Calculates the average energy of that particle, or returns None if not found.
     - `max_energy_of_particle(data, particle_name)`: Finds the maximum energy for that particle, or None if not found.

  5. **Output display** showing counts and energies formatted to two decimal places.

---

### Function Descriptions

- **validate_args()**
  Checks the command-line arguments:
  - Ensures exactly one argument (the CSV filename) is provided.
  - Checks the file extension is `.csv`.
  - Attempts to open the file to confirm it exists.
  If any check fails, the program exits with an appropriate error message.

- **load_data(filename)**
  Opens the CSV file and reads the contents using Python’s built-in `csv.DictReader`.
  Converts each row into a dictionary with `"particle"` and `"energy"` (converted to float).
  Handles errors such as missing file, missing columns, or invalid energy values.

- **count_particles(data, particle_name)**
  Iterates over the data list and counts how many times the particle (case-insensitive) appears.

- **average_energy_of_particle(data, particle_name)**
  Computes the mean energy of all particles matching the name. Returns None if no matches.

- **max_energy_of_particle(data, particle_name)**
  Finds the highest energy recorded for the specified particle. Returns None if no matches.



# Why This Matters

Analyzing particle data is fundamental in experimental physics to understand the behavior and properties of subatomic particles. Programs like this provide basic tools to extract meaningful statistics from raw experimental data — a first step before more advanced statistical or machine learning techniques.

At facilities like CERN, massive amounts of particle data are generated daily. Automating data validation, cleaning, and analysis is critical to accelerating discoveries and confirming theoretical physics models.



# Tests

Unit tests are provided (using `pytest`) to verify the correctness of each function including edge cases:

- Proper loading of CSV data.
- Correct counting, averaging, and max calculations for particle energies.
- Validation of command-line arguments with appropriate error handling.


# How to Run

1. Prepare your CSV data file with columns `particle` and `energy`.
2. Run the script from the command line with the CSV filename as the only argument.
3. When prompted, enter the particle name you want to analyze.
4. View the output statistics.
