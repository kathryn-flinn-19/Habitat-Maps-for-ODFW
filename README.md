# Habitat Maps for ODFW

An OSU CS Capstone project for the Oregon Department of Fish and Wildlife (ODFW). The goal is an accessible tool that lets wildlife experts view and edit species range and habitat maps, built from existing USGS maps and from machine-learning approaches, and that is easy to download, run and use.

**Status:** design phase (fall 2026). The team has choseb the application's stack; see [Design](docs/design.md). What runs today is the starter script, which the team has annotated: it turns a USGS Gap Analysis Project (GAP) species habitat model into a habitat map, using three of the project's eleven planned data sources. It can run for two species, the kit fox, and the western toad, and saves a PNG for each species' habitat map.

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

Follow the [starter script setup guide](starter_script/README.md) to install conda and the dependencies (matplotlib, geopandas, rasterio). It also covers adding conda to your PATH on Windows.

### 3. Download the required data layers

The data layers can be downloaded from [this Google Drive folder](https://drive.google.com/drive/u/0/folders/17yhUareEV8uK9SJkbQap_B0jqbHZdGXT). Note that, in the current starter script, only the elevation, Gap, and hydrology layers are referenced; however, the other layers will be incorporated into the script during Winter term.

After downloading the data, unzip it into your `starter_script` folder such that your folder layout has `starter_script/data/hydro`, `starter_script/data/elevation`, etc.

Do not commit these downloads; they are too large for GitHub. Never commit data ODFW shares with the team that is not public, or paste it into AI tools; see [Contributing](CONTRIBUTING.md).

### 4. Run it

From `starter_script/`:

```bash
mkdir figures
python script.py
```

The script prints `Saved figures/kit_fox_habitat_map.png` when it finishes. Habitat cells are light blue and iNaturalist sightings are red dots.

## Adding a species

1. Download the species' GAP habitat model (JSON) and range (shapefile) from ScienceBase into `data/species/<species>/`.
2. Optionally download its iNaturalist observation data from ScienceBase into the same folder as specified in (1).
3. Write `data/species/<species>/<species>.yaml` with `habitat_model` (required), `species_range` (required), and `inaturalist_observations` (optional).
4. Add a function like `kit_fox_main()` in `script.py` that calls `plot_species_habitat` with that YAML, and call it from `main()`.

The habitat model JSON must contain both a Northwest and a Southwest model. `yuma_bat_main()` and `western_toad_main()` are stubs; their config files do not exist yet.

## Front End

As of right now, the front end is a separate entity from the inherited codebase and requires D3.js and Svelte/SvelteKit as dependencies; these can be installed through NPM in any order:

`npm i or npm install`
or
` npm install svelte`
` npm install D3`

To launch the front end run the following commands:

```bash
cd Habitat-Maps-for-ODFW/starter_script/frontend
npm run dev
```
From there, ctrl + click on the localhost link provided in the terminal

## Front End

As of right now, the front end is a separate entity from the inherited codebase and requires D3.js and Svelte/SvelteKit as dependencies; these can be installed through NPM in any order:

`npm i or npm install`
or
` npm install svelte`
` npm install D3`

To launch the front end run the following commands:

```bash
cd Habitat-Maps-for-ODFW/starter_script/frontend
npm run dev
```
From there, ctrl + click on the localhost link provided in the terminal

## Known limitations

- The map plots every iNaturalist observation, including ones not yet research grade.
- The GAP models and land cover describe conditions around 2001.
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
