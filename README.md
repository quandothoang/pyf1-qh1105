# pyf1-qh1105

Calculate F1 race statistics and driver performance metrics!

TestPyPi URL: https://test.pypi.org/project/pyf1-qh1105/


## Installation

```bash
pip install pyf1-qh1105
```

## Usage

`pyf1_qh1105` can be used to analyze F1 lap times:

```python
from pyf1_qh1105.example import parse_lap_time, calculate_avg_lap, find_fastest_lap

# Parse a lap time string to seconds
lap_time = parse_lap_time("1:32.456")
print(lap_time)  # 92.456

# Calculate average lap time
lap_times = [92.456, 93.123, 91.876, 92.001]
avg = calculate_avg_lap(lap_times)
print(f"Average: {avg:.3f} seconds")

# Find the fastest lap
lap_num, fastest = find_fastest_lap(lap_times)
print(f"Fastest lap: Lap {lap_num} with {fastest} seconds")
```

## Contributing

Interested in contributing? Check out the contributing guidelines. Please note that this project is released with a Code of Conduct. By contributing to this project, you agree to abide by its terms.

## License

`pyf1-qh1105` was created by Quan Hoang. It is licensed under the terms of the MIT license.
