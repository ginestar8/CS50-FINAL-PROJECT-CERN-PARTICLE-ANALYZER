import pytest
import sys
from project import load_data, count_particles, average_energy_of_particle, max_energy_of_particle, validate_args

# Test loading data from a CSV file and check basic properties
def test_load_data():
    data = load_data("data.csv")
    assert data is not None
    assert len(data) > 0
    assert "particle" in data[0]
    assert "energy" in data[0]

# Test counting occurrences of particles in data
def test_count_particles():
    data = [
        {"particle": "electron", "energy": 10.5},
        {"particle": "proton", "energy": 15.2},
        {"particle": "electron", "energy": 11.0},
    ]
    assert count_particles(data, "electron") == 2
    assert count_particles(data, "proton") == 1
    assert count_particles(data, "muon") == 0

# Test calculating average energy for a given particle
def test_average_energy_of_particle():
    data = [
        {"particle": "electron", "energy": 10.5},
        {"particle": "electron", "energy": 11.5},
        {"particle": "proton", "energy": 15.2},
    ]
    avg = average_energy_of_particle(data, "electron")
    assert avg == pytest.approx((10.5 + 11.5) / 2)
    avg_none = average_energy_of_particle(data, "muon")
    assert avg_none is None

# Test finding the maximum energy of a given particle
def test_max_energy_of_particle():
    data = [
        {"particle": "electron", "energy": 10.5},
        {"particle": "electron", "energy": 12.3},
        {"particle": "electron", "energy": 11.8},
        {"particle": "proton", "energy": 15.2},
    ]
    assert max_energy_of_particle(data, "electron") == 12.3
    assert max_energy_of_particle(data, "proton") == 15.2
    assert max_energy_of_particle(data, "muon") is None

# Test validate_args function handling different command-line argument errors
def test_validate_args():
    test_cases = [
        (["script.py"], "Too few command-line arguments"),
        (["script.py", "file1.csv", "file2.csv"], "Too many command-line arguments"),
        (["script.py", "file.txt"], "Not a CSV file"),
        (["script.py", "not_exist.csv"], "Could not read file: not_exist.csv"),
    ]

    for argv, expected_msg in test_cases:
        sys.argv = argv # Simulate command-line arguments
        with pytest.raises(SystemExit) as exc_info:  # Capture the SystemExit exception
            validate_args()# Run the function that should exit on invalid args

    assert expected_msg in str(exc_info.value) # Check the exit message matches ex
