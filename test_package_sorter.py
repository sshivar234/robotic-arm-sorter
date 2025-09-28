from package_sorter import sort

def test_standard_packages():
    assert sort(10, 10, 10, 5) == "STANDARD"
    assert sort(50, 50, 50, 10) == "STANDARD"
    assert sort(99, 99, 99, 15) == "STANDARD"
    assert sort(99, 99, 99, 19) == "STANDARD"
    print("Standard packages test passed")

def test_bulky_packages():
    assert sort(150, 10, 10, 5) == "SPECIAL"
    assert sort(10, 150, 10, 5) == "SPECIAL"
    assert sort(10, 10, 150, 5) == "SPECIAL"
    assert sort(100, 100, 100, 5) == "SPECIAL"
    assert sort(200, 200, 200, 5) == "SPECIAL"
    print("Bulky packages test passed")

def test_heavy_packages():
    assert sort(10, 10, 10, 20) == "SPECIAL"
    assert sort(10, 10, 10, 25) == "SPECIAL"
    assert sort(50, 50, 50, 30) == "SPECIAL"
    print("Heavy packages test passed")

def test_rejected_packages():
    assert sort(150, 10, 10, 20) == "REJECTED"
    assert sort(10, 150, 10, 20) == "REJECTED"
    assert sort(10, 10, 150, 20) == "REJECTED"
    assert sort(100, 100, 100, 20) == "REJECTED"
    assert sort(200, 200, 200, 30) == "REJECTED"
    print("Rejected packages test passed")

def test_edge_cases():
    assert sort(0, 0, 0, 0) == "STANDARD"
    assert sort(150, 0, 0, 0) == "SPECIAL"
    assert sort(0, 0, 0, 20) == "SPECIAL"
    assert sort(150, 0, 0, 20) == "REJECTED"
    assert sort(100, 100, 100, 19) == "SPECIAL"
    assert sort(100, 100, 100, 20) == "REJECTED"
    print("Edge cases test passed")

def test_volume_boundary():
    assert sort(100, 100, 99, 5) == "STANDARD"
    assert sort(100, 100, 100, 5) == "SPECIAL"
    assert sort(100, 100, 101, 5) == "SPECIAL"
    print("Volume boundary test passed")

def test_mass_boundary():
    assert sort(10, 10, 10, 19) == "STANDARD"
    assert sort(10, 10, 10, 20) == "SPECIAL"
    assert sort(10, 10, 10, 21) == "SPECIAL"
    print("Mass boundary test passed")

def test_dimension_boundary():
    assert sort(149, 10, 10, 5) == "STANDARD"
    assert sort(150, 10, 10, 5) == "SPECIAL"
    assert sort(151, 10, 10, 5) == "SPECIAL"
    print("Dimension boundary test passed")

def run_all_tests():
    print("Running package sorter tests...\n")
    test_standard_packages()
    test_bulky_packages()
    test_heavy_packages()
    test_rejected_packages()
    test_edge_cases()
    test_volume_boundary()
    test_mass_boundary()
    test_dimension_boundary()
    print("\nAll tests passed!")

if __name__ == "__main__":
    run_all_tests()
