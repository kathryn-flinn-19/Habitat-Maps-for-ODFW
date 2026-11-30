# Setup instructions:
## Setting up Anaconda on your computer
- [Download Anaconda3 or Miniconda 3](https://www.anaconda.com/download)
- Open an Anaconda command prompt and enter `where conda` to find paths to your Anaconda installations. 
- Open `Edit System Environment Variables` in your computer's control panel.
- Click environment variables, select "Path" under User variables, and hit edit. 
- Using the output from `where conda, add the following paths to your Path environment variable:
    - C:/Users/<your_username>/miniconda3
    - C:/Users/<your_username>/miniconda3/Library/bin
    - C:/Users/<your_username>/miniconda3/Scripts

## Adding a Conda virtual environment to your code
- Add a Conda virtual environment to manage this folder. To make it easier to reference the virtual environment in future steps, it is recommended to give it an actual name, such as `conda_env`. 
- Relaunch your terminal session, then call `conda activate conda_env` to activate your virtual environment. If this is successful, the next prompt to be printed will be your cwd path, prefaced with (`conda_env`).

## Install dependencies
- Call `conda install conda-forge::matplotlib` to install matplotlib.
    - Note: this should also install `numpy`.
- Call `conda install geopandas` to install geopandas.
    - Note: this should also install `pandas`.
- Call `conda install rasterio` to install rasterio.
- Troubleshooting: these commands may fail at first if you have not accepted the Anaconda terms of service. The error message will tell you what commands to run to accept the terms of service; simply copy and paste these into an Anaconda prompt, then restart your shell session.

## Download and set up required data
- [Download the USGS raster data layers, clipped to Oregon.](https://drive.google.com/drive/u/0/folders/17yhUareEV8uK9SJkbQap_B0jqbHZdGXT)
- Unzip this file and put the contents into your `data` folder.

## Set your data paths
### In script.py/RegionalDataLayers():
- Set your `northwest.gap_land_cover` to the path to the raster dataset inside the downloaded folder, such as `C:\Users\<your_username>\Downloads\lcgap_nw\lcgap_nw`
- Set your `northwest.elevation` to the path to the raster dataset inside the downloaded folder, such as `C:\Users\<your_username>\Downloads\elev_nw\elev_nw`
- Set your `northwest.hydrography` to the path to `data/hydrography/GAPHydroData/nw`
- Set your `southwest.gap_land_cover` to the path to the raster dataset inside the downloaded folder, such as `C:\Users\<your_username>\Downloads\lcgap_sw\lcgap_sw`
- Set your `southwest.elevation` to the path to the raster dataset inside the downloaded folder, such as `C:\Users\<your_username>\Downloads\elev_sw\elev_sw`
- Set your `state_boundaries` variable to the path to `data/boundaries/cb_2024_us_state_20m.shp`.

### In data/species/kitfox/kit_fox.yaml:
- Set your `habitat_model` variable to the path to `data\species\kit_fox\mKIFOx_CONUS_HabModel_2001v1.json`
- Set your `species_range` variable to the path to `data\species\kit_fox\mKIFOx_CONUS_Range_2001v1.shp`
- Set your `inaturalist_observations` variable to the path to `data\species\kit_fox\inaturalist\observations-758741.csv`

## Front End

As of right now, the front end is a separate entity from the inherited codebase and requires D3.js and Svelte/SvelteKit as dependencies; these can be installed through NPM in any order:

` npm install svelte`
` npm install D3`

To launch the front end run the following commands:

```bash
cd Habitat-Maps-for-ODFW/starter_script/frontend
npm run dev
```
From there, ctrl + click on the localhost link provided in the terminal