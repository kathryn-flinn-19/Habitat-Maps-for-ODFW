# Habitat Maps for ODFW

An OSU CS Capstone project for the Oregon Department of Fish and Wildlife (ODFW). The goal is an accessible tool that lets wildlife experts view and edit species range and habitat maps, built from existing USGS maps and from machine-learning approaches, and that is easy to download, run and use.

**Status:** design phase (fall 2026). The team has chosen the application's stack; see [Design](docs/design.md). What runs today is the starter script, which the team has annotated: it turns a USGS Gap Analysis Project (GAP) species habitat model into a habitat map, using three of the project's eleven planned data sources. It can run for two species, the kit fox and the western toad, and saves a PNG for each species' habitat map. Additionally, we have a simple Oregon HUC selector to act as the walking skeleton of our frontend UI; see [Front end](#front-end) for more details.

## Project layout

```
.github/workflows/ci.yml   CI (checks out the repo and runs linter and map layer logic tests)
docs/                      Requirements, design and risk register
starter_script/
  script.py                The habitat map pipeline
  README.md                Detailed Windows/conda setup notes
  util/
    parse_ruleset.py       Parses species deductive ruleset JSONs for use in analysis
  frontend/                Provides walking skeleton's HUC selection UI
    src/                   Frontend code
      lib/                 Importable elements
        assets/            
      routes/              App pages and layouts
        +layout.svelte     Layout to apply to the entire app
        +page.svelte       Main landing page for the app
    static/                Contains GeoJSON for HUC selection
```

## How the starter script works

`starter_script/script.py` builds one yes/no layer per rule and keeps the cells where every rule is true:

1. **Land cover:** the cell's GAP land cover class is one of the species' primary ecosystems.
2. **Elevation:** the cell is within the model's minimum and maximum elevation.
3. **Hydrography:** the cell is within the model's distance buffers from or into flowing water, open water or wet vegetation.
4. **Range:** the cell is inside the species' known range polygon, when one is configured.

It does this for the GAP Northwest region and draws the map in the Albers equal-area projection (EPSG:5070) to project the latitude and longitude into planar coordinates.

## Quickstart

From a clean clone to `figures/kit_fox_habitat_map.png`. Plan for the data downloads to take a while; they are large.

### 1. Clone the repository

```bash
git clone https://github.com/kathryn-flinn-19/Habitat-Maps-for-ODFW.git
cd Habitat-Maps-for-ODFW/starter_script
```

### 2. Create the Python environment

#### Setting up Anaconda on your computer

- [Download Anaconda3 or Miniconda 3](https://www.anaconda.com/download)
- Open an Anaconda command prompt and enter `where conda` to find paths to your Anaconda installations. 
- Open `Edit System Environment Variables` in your computer's control panel.
- Click environment variables, select "Path" under User variables, and hit edit. 
- Using the output from `where conda, add the following paths to your Path environment variable:
    - C:/Users/<your_username>/miniconda3
    - C:/Users/<your_username>/miniconda3/Library/bin
    - C:/Users/<your_username>/miniconda3/Scripts

#### Adding a Conda virtual environment to your code

- Add a Conda virtual environment to manage this folder. To make it easier to reference the virtual environment in future steps, it is recommended to give it an actual name, such as `conda_env`. 
- Relaunch your terminal session, then call `conda activate conda_env` to activate your virtual environment. If this is successful, the next prompt to be printed will be your cwd path, prefaced with (`conda_env`).

#### Install dependencies

- Call `conda install conda-forge::matplotlib` to install matplotlib.
    - Note: this should also install `numpy`.
- Call `conda install geopandas` to install geopandas.
    - Note: this should also install `pandas`.
- Call `conda install rasterio` to install rasterio.
- Call `conda install conda-forge::pytest` to install pytest.
- Troubleshooting: these commands may fail at first if you have not accepted the Anaconda terms of service. The error message will tell you what commands to run to accept the terms of service; simply copy and paste these into an **Anaconda prompt**, then restart your shell session.

### 3. Download and extract the required data layers

The data layers can be downloaded from [this Google Drive folder](https://drive.google.com/drive/u/0/folders/17yhUareEV8uK9SJkbQap_B0jqbHZdGXT). Note that, in the current starter script, only the elevation, Gap, and hydrology layers are referenced; however, the other layers will be incorporated into the script during Winter term.

After downloading the data, unzip it into your `starter_script` folder such that your `starter_script/data` folder looks like this:

```
starter_script/
  data/
    species/
      kit_fox/
      western_toad/
      . . .               Other species folders; excluded here for simplicity
    boundaries/
    elevation/
    gap_map/
    hydro/
    . . .                 Other data layer folders; excluded here for simplicity
```

Do not commit these downloads; they are too large for GitHub. Never commit data ODFW shares with the team that is not public, or paste it into AI tools; see [Contributing](CONTRIBUTING.md).

### 4. Run it

From `starter_script/`:

```bash
python script.py
```

The script prints `Saved figures/kit_fox_habitat_map.png` and `Saved figures/western_toad_habitat_map.png` when it finishes. Habitat cells are light blue and iNaturalist sightings are red dots.

### 5. Testing
All tests are found in `starter_script/tests`. Run these tests with **pytest**, not by running a test file with Python.
`conftest.py` makes `script.py` importable and sets the working folder to `starter_script/`.
Only pytest loads it, so `python test_data_integrity.py` fails with `ModuleNotFoundError`.

#### Prerequisite: Environment and data set-up

Make sure you have your virtual environment set up with all dependencies downloaded before running tests. To check your setup:

```
python -m pytest --version
python -c "import geopandas, rasterio"
```

The tests read the data files in `starter_script/data/`. Therefore, it is critical to download and set up the required data, [as detailed above](#3-download-and-extract-the-required-data-layers). Without these files, tests that need them --- such as those in `starter_script/tests/test_data_integrity` --- will fail.

#### Run the tests

From the repo root:

```
python -m pytest starter_script/tests -v
```

From `starter_script/`, drop the folder name: `python -m pytest tests -v`.

| To | Add |
|---|---|
| Run one file | the file's path, e.g. `starter_script/tests/test_data_integrity.py` |
| Run one test or species in `test_data_integrity` | `-k kit_fox` |
| See printed output, such as IoU scores | `-s` |

For example, to see the kit fox raster comparison scores:

```
python -m pytest starter_script/tests/test_raster_comparison.py -v -s -k kit_fox
```

#### What the tests check

- **`test_data_integrity.py`:** each species' config and data files exist and load, the state boundaries include Oregon, each `*_main` function in `script.py` points to a real config.
- **`test_script_functionality.py`:** Functions in the script that build and combine Raster Map layers do so correctly.

#### Common mistakes

- **`ModuleNotFoundError: No module named 'script'`:** the test file was run with `python` or VS Code's **Run Python File**. Use pytest, or the **Testing** panel (beaker icon) in VS Code.
- **`No module named pytest`:** pytest isn't installed in the active environment. See step 1.
- **`0 selected` / `deselected`:** `pytest -m <file>` selects markers, not files. Pass the file path without `-m`.
- **`zsh: parse error`:** check `-k` names for typos such as `kit)fox`.

## Expanding the script: Adding a species

1. Download the species' GAP habitat model (JSON) and range (shapefile) from ScienceBase into `data/species/<species>/`.
2. Optionally download its iNaturalist observation data from ScienceBase into the same folder as specified in (1).
3. Write `data/species/<species>/<species>.yaml` with `habitat_model` (required), `species_range` (required), and `inaturalist_observations` (optional).
4. Add a function like `kit_fox_main()` in `script.py` that calls `plot_species_habitat` with that YAML, and call it from `main()`.

The habitat model JSON must contain a Northwest model. `yuma_bat_main()` is a stub; its config file does not exist yet.

## Front End

As of right now, the front end is a separate entity from the inherited codebase. It provides the walking skeleton's HUC selection UI, and will be expanded during Winter term to include a way to view and modify generated habitat maps and deductive rulesets. The front end requires D3.js and Svelte/SvelteKit as dependencies; these can be installed through NPM in any order. **Remember to install these dependencies in `starter_script/frontend`**. 

```bash
  cd starter_script/frontend
  npm i or npm install
```

Or:

```bash
  cd starter_script/frontend
  npm install svelte
  npm install D3
```

To launch the front end after installing dependencies, run the following commands. Note that this command assumes that you are in `starter_script/frontend`; if you are not, run `cd starter_script/frontend` to get there before running the following command.

```bash
npm run dev
```
From there, ctrl + click on the localhost link provided in the terminal.

## Known limitations

- The map plots every iNaturalist observation, including ones not yet research grade.
- The GAP models and land cover describe conditions around 2001.
- Only three of the eleven data layers are supported in the script so far.
- Output is a PNG image only.

## Documentation

- [Requirements](docs/requirements.md)
- [Technical design](docs/design.md)
- [Risk register](docs/risks.md)
- [Contributing](CONTRIBUTING.md)

## Data sources

- USGS Gap Analysis Project species habitat models, species observation data, and data layers were taken from [ScienceBase](https://www.sciencebase.gov/), though the clipped data can be found in [this drive](https://drive.google.com/drive/u/0/folders/17yhUareEV8uK9SJkbQap_B0jqbHZdGXT).
- U.S. Census Bureau cartographic boundary file `oregon.shp`; recall that this can also be found in the above drive. 
- All species observation data on ScienceBase originate from [iNaturalist](https://www.inaturalist.org/), shared by their observers under the license on each record.

## Team

Oregon State University CS Capstone, working with the Oregon Department of Fish and Wildlife. Roles rotate each term; for fall 2026:

| Role | Name |
|------|------|
| Project Manager | Julie Feldhousen |
| Quality Owner (repo, CI, releases) | Adison Daggett |
| AI Coordinator; Testing and QA Lead | Jae Grunwald |
| Documentation Manager | Kathryn Flinn |

For setup or CI problems, contact the Quality Owner. For questions about scope or the partner, contact the Project Manager. How to contribute is in [CONTRIBUTING.md](CONTRIBUTING.md).

## License

No license has been chosen yet; until one is, all rights are reserved by the authors.
