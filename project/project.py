import csv
import sys

def main():
    #Ask user which file to extract the data
    filename = validate_args()

    #Gets the data from the file
    data = load_data(filename)
    if data is None:
        sys.exit("Data couldn't be extracted") #Exit if loading failed

    #Input particle name
    particle_name = input("Enter the particle name to analyze: ")

    #Function count_particles to count how many of them are in the file
    particle_count = count_particles(data, particle_name)

    #Function average_energy to get the average energy of the particle selected
    avg_energy = average_energy_of_particle(data, particle_name)

    #function max_energy to get the maximum energy that a particle has emited in the experiment
    max_energy = max_energy_of_particle(data, particle_name)

    #printing results after the functions return the,
    print(f"Number of '{particle_name}' particles: {particle_count}")
    if avg_energy is not None:
        print(f"Average energy of '{particle_name}': {avg_energy:.2f} GeV")
    else:
        print(f"No data found for particle '{particle_name}'.")

    if max_energy is not None:
        print(f"Maximum energy of '{particle_name}': {max_energy:.2f} GeV")
    else:
        None

#function to validate the user's input
def validate_args():
    # Validate number of command-line arguments
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]

    # Validate file extension
    if not filename.lower().endswith(".csv"):
        sys.exit("Not a CSV file")

    # Validate file existence by trying to open it
    try:
        with open(filename, newline="") as f:
            pass
    except FileNotFoundError:
        sys.exit(f"Could not read file: {filename}")

    return filename


#Function to load particle data from a CSV file.
#returns a list of dictionaries with keys 'particle' and 'energy'.
def load_data(filename):

    data = []
    try:
        with open(filename, newline="") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # Convert energy to float and save particle and energy in the list
                data.append({
                    "particle": row["particle"],
                    "energy": float(row["energy"])
                })

#errors that may be raised
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return None
    except KeyError:
        print("Error: CSV file missing required columns 'particle' or 'energy'.")
        return None
    except ValueError:
        print("Error: Could not convert energy to float.")
        return None
    return data

#function to count how many times a particle appears in the data.
def count_particles(data, particle_name):
    count = 0
    for item in data:
        if item["particle"].lower() == particle_name.lower():
            count += 1
    return count

#function to calculate the average energy of the given particle in the data.
#Returns None if particle not found.
def average_energy_of_particle(data, particle_name):
    total_energy = 0
    count = 0
    for item in data:
        if item["particle"].lower() == particle_name.lower():
            total_energy += item["energy"]
            count += 1
    if count == 0:
        return None
    return total_energy / count

#function to find the highest energy value for the given particle.
def max_energy_of_particle(data, particle_name):
    max_energy = None
    for item in data:
        if item["particle"].lower() == particle_name.lower():
            if max_energy is None or item["energy"] > max_energy:
                max_energy = item["energy"]
    return max_energy

if __name__ == "__main__":
    main()
