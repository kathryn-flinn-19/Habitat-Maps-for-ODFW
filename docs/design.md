### Technical Design

**Front-end and back-end language:** Python

**Front-end Frameworks:** Svelte, d3

**Backend Libraries/APIs:** Geopandas, Rasterio, Shapely, Pyproj, Pyogiro, NumPy, Pandas, Matplotlib, GDAL

**Deployment (Long-term):** Locally hosted web app

**Data storage:** Users will download the data layers and species data from [this Google Drive folder](https://drive.google.com/drive/u/0/folders/17yhUareEV8uK9SJkbQap_B0jqbHZdGXT) and will store them locally in `starter_script/data`.

**Deployment (Fall term):** Per the recommendation and agreement with our Project Partner, we will not have a fully deployed application this term and will instead focus our energy on the design process and architecture. The "Walking Skeleton" is the final product of this term, and will include a simple frontend that displays a map of Oregon with HUCs that can be selected and de-selected. Note that this Walking Skeleton will be expanded during Winter Term to allow users to display, edit, and export generated habitat maps and deductive rulesets. More information on deployment and rollbacks can be found in [CONTRIBUTING.md](../CONTRIBUTING.md#release-process).

## User Context Diagram 1

<picture>
 <source media="(prefers-color-scheme: dark)" srcset="./diagrams/User1.svg">
 <source media="(prefers-color-scheme: light)" srcset="./diagrams/User1.svg">
 <img alt="Diagram detailing the basic parts of the Habitat Map app" src="./diagrams/User1.svg">
</picture>

## User Context Diagram 2

<picture>
 <source media="(prefers-color-scheme: dark)" srcset="./diagrams/User2.svg">
 <source media="(prefers-color-scheme: light)" srcset="./diagrams/User2.svg">
 <img alt="Diagram detailing the front end, back end, and data storage of the Habitat Map app" src="./diagrams/User2.svg">
</picture>


## Backend Context Diagram
<picture>
 <source media="(prefers-color-scheme: dark)" srcset="./diagrams/Backend.svg">
 <source media="(prefers-color-scheme: light)" srcset="./diagrams/Backend.svg">
 <img alt="Diagram going into the technical details of the backend based on how our starter script works" src="./diagrams/Backend.svg">
</picture>

## Frontend Context Diagram
<picture>
 <source media="(prefers-color-scheme: dark)" srcset="./diagrams/FrontEnd.svg">
 <source media="(prefers-color-scheme: light)" srcset="./diagrams/FrontEnd.svg">
 <img alt="Diagram going into the technical details of the frontend based on the page.svelte file" src="./diagrams/FrontEnd.svg">
</picture>


