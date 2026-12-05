## Running the tests

Run the tests with **pytest**, not by running a test file with Python.
`conftest.py` makes `script.py` importable and sets the working folder to `starter_script/`.
Only pytest loads it, so `python test_data_integrity.py` fails with `ModuleNotFoundError`.

### 1. Set up the environment (once)

**Starting fresh:**

```
conda create -n habitat -c conda-forge python=3.11 geopandas rasterio pandas "numpy<3" matplotlib pytest ruff
conda activate habitat
```

**Already have a conda environment for the starter script:** activate it, then add the test tools:

```
conda activate <your-env>
pip install -r starter_script/tests/requirements-dev.txt
```

Run `conda activate` in every new terminal. In VS Code, also run **Python: Select Interpreter** and pick the environment.

To check your setup:

```
python -m pytest --version
python -c "import geopandas, rasterio"
```

### 2. Get the data

The tests read the data files in `starter_script/data/`. Git ignores most of them because they are large, so a fresh clone only has the kit fox files and the state boundaries.

| File or folder | Used for |
|---|---|
| `data/gap_map/lcgap_nw.tif` | land cover |
| `data/elevation/elev_nw_oregon.tif` | elevation |
| `data/hydro/s0t1v0n0.tif`, `s0t2v0n0.tif`, `s0t3v0n0.tif` | hydrography |
| `data/species/<species>/` | each species' YAML, habitat model, range and iNaturalist sightings |
| `data/species/<species>/*HabMap*.tif` | the USGS habitat map, used only by the raster comparison |

Without these files, tests that need them will fail.

### 3. Run the tests

From the repo root:

```
python -m pytest starter_script/tests -v
```

From `starter_script/`, drop the folder name: `python -m pytest tests -v`.

| To | Add |
|---|---|
| Run one file | the file's path, e.g. `starter_script/tests/test_data_integrity.py` |
| Run one test or species | `-k kit_fox` |
| See printed output, such as IoU scores | `-s` |

For example, to see the kit fox raster comparison scores:

```
python -m pytest starter_script/tests/test_raster_comparison.py -v -s -k kit_fox
```

### What the tests check

- **`test_data_integrity.py`:** each species' config and data files exist and load, the state boundaries include Oregon, each `*_main` function in `script.py` points to a real config, and `combine_candidate_maps` combines layers correctly.
- **`test_raster_comparison.py`:** for each species with a USGS `HabMap` tif, builds our habitat map and compares it with the USGS map cell by cell. It fails if the overlap (IoU) is below the threshold. Species without a tif are not tested.

### Common mistakes

- **`ModuleNotFoundError: No module named 'script'`:** the test file was run with `python` or VS Code's **Run Python File**. Use pytest, or the **Testing** panel (beaker icon) in VS Code.
- **`No module named pytest`:** pytest isn't installed in the active environment. See step 1.
- **`0 selected` / `deselected`:** `pytest -m <file>` selects markers, not files. Pass the file path without `-m`.
- **`zsh: parse error`:** check `-k` names for typos such as `kit)fox`.