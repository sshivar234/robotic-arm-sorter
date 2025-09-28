# Robotic Arm Package Sorter

A Python implementation for sorting packages in Thoughtful's robotic automation factory based on their volume and mass.

## Overview

This system automatically sorts packages into three different stacks:
- **STANDARD**: Normal packages that can be handled automatically
- **SPECIAL**: Packages that are either heavy or bulky and require special handling
- **REJECTED**: Packages that are both heavy and bulky and cannot be processed

## Sorting Rules

### Bulky Package Detection
A package is considered bulky if:
- Volume (Width × Height × Length) ≥ 1,000,000 cm³, OR
- Any dimension (Width, Height, or Length) ≥ 150 cm

### Heavy Package Detection
A package is considered heavy if:
- Mass ≥ 20 kg

### Stack Assignment
- **STANDARD**: Not bulky AND not heavy
- **SPECIAL**: Bulky OR heavy (but not both)
- **REJECTED**: Bulky AND heavy

## Files

- `package_sorter.py` - Main sorting function
- `test_package_sorter.py` - Comprehensive test suite
- `README.md` - This documentation


## Examples

```python
# Standard package
sort(10, 10, 10, 5)  # Returns "STANDARD"

# Bulky package (large volume)
sort(100, 100, 100, 5)  # Returns "SPECIAL"

# Heavy package
sort(10, 10, 10, 25)  # Returns "SPECIAL"

# Rejected package (both bulky and heavy)
sort(150, 10, 10, 20)  # Returns "REJECTED"
```

## Running Tests

Execute the test script to verify all functionality:

```bash
python test_package_sorter.py
```

The test suite covers:
- Standard package scenarios
- Bulky package detection
- Heavy package detection
- Rejected package combinations
- Edge cases and boundary conditions
- Volume and mass boundary testing
- Dimension boundary testing

## Input Parameters

- `width` (float): Package width in centimeters
- `height` (float): Package height in centimeters  
- `length` (float): Package length in centimeters
- `mass` (float): Package mass in kilograms

## Output

Returns a string indicating the target stack:
- `"STANDARD"` - Normal handling
- `"SPECIAL"` - Special handling required
- `"REJECTED"` - Cannot be processed
