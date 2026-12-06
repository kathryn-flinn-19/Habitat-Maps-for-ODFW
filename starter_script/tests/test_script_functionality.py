import numpy as np
import pytest
import rasterio
import script

"""
    Tests map layer generation / combination functionality. These tests are 
    data layer agnostic, meaning they do not test the generation of a map given 
    a real data layer.
"""

# Core-logic tests: Layer combination
# helper function for retrieving Grid specs
def _grid(height, width):
    return script.GridSpec (
        height=height,
        width=width,
        bounds=rasterio.coords.BoundingBox(0.0, 0.0, float(width), float(height)),
    )

# helper function for constructing a Raster Map
def _rmap(values, mask=False):
    # Build a RasterMap from a 2-D list; 'mask' may be false or a 2-D list.
    data = np.ma.array(np.array(values, dtype=np.uint8), mask=mask)
    return script.RasterMap(data=data, grid=_grid(len(values), len(values[0])))

def _values(raster_map):
    # Unmasked cells as plain 0/1 ints (masked cells -> 0).
    return raster_map.data.filled(0).astype(int).tolist()

# check that the combine_candidate_maps function is actually performs a logical 
# AND across all of the inputted maps' data
def test_combine_is_logical_and():
    # FR-1: a displayed map is the logical INTERSECTION of its layers.
    a = _rmap([[1, 1], [1, 0]])
    b = _rmap([[1, 0], [1, 1]])
    out = script.combine_candidate_maps(a, b)
    assert _values(out) == [[1, 0], [1, 0]]

# tests that a combination of candidate maps has a mask that is ALSO the correct
# combination of the inputted mask arrays
def test_combine_mask_is_union_of_masks():
    # A cell is "unknown" in the combined map if it is unknown in ANY layer.
    a = _rmap([[1, 1], [1, 1]], mask=[[True, True], [False, False]])
    b = _rmap([[1, 1], [1, 1]], mask=[[True, False], [True, False]])
    out = script.combine_candidate_maps(a, b)
    assert np.array_equal(
        np.ma.getmaskarray(out.data),
        np.array([[True, True], [True, False]]),
    )

# tests that trying to combine maps with different Grid bounds fails
def test_combine_rejects_mismatched_grids():
    a = _rmap(([1, 1,], [1, 1]))
    shifted = script.GridSpec(
        height=2,
        width=2,
        bounds=rasterio.coords.BoundingBox(10.0, 10.0, 12.0, 12.0),
    )
    b = script.RasterMap(data=a.data.copy(), grid=shifted)
    with pytest.raises(ValueError, match="same grid"):
        script.combine_candidate_maps(a, b)

# test that trying to combine an empty set of maps fails
def test_combine_requires_at_least_one_map():
    with pytest.raises(ValueError):
        script.combine_candidate_maps()

# make sure the combine_candidate_maps function does not modify its inputted maps and their masks.
def test_combine_does_not_mutate_input_mask():
    a = _rmap([[1, 1], [1, 1]], mask=[[False, True], [False, False]])
    b = _rmap([[1, 1], [1, 1]], mask=[[True, False], [False, False]])
    original = np.ma.getmaskarray(a.data).copy()
    script.combine_candidate_maps(a, b)
    assert np.array_equal(np.ma.getmaskarray(a.data), original)
