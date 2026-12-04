## Project Overview
This project is part of OSU CS Capstone and is being developed for the Oregon Department of
Fish and Wildlife (ODFW). The goal is to create an accessible tool that allows wildlife experts to
view and edit species range and habitat maps. The tool should support existing USGS maps as
well as maps developed using machine learning approaches. Accessibility is a major project
priority. The application should be easy to download, run, and use.
## Project Status
The project is in its initial development stage. An existing Python script can display habitat maps
for two species using three of eleven data sources, but most of the application will be developed
from scratch. The tech stack has been decided and is explained in `design.md`.
## Team Conventions
- Follow the team's `CONTRIBUTING.md` for development workflow, code review, testing, and documentation expectations.
- Prioritize readable, maintainable code over quick implementations.
- Write and review code so that contributors understand the implementation. That is to say, write comments as needed to explain complex logic or processes.
- Keep documentation up to date as the project evolves.
- Technology stack and architecture: specified in `design.md`. Python is used for the backend, with the Geopandas, numpy, matplotlib, and rasterio being the main libraries used for map generation. The frontend utilizes Svelte and d3. The data layers for the map generation will be stored locally by the user, and must be placed in the `starter_script/data` folder. 
- Branching conventions can be found in `CONTRIBUTING.md`.
- Set-up instructions can be found in `README.md`.
- Code must be linted and formatted by Ruff before it can be merged into main.

## To Be Added as the Project Develops
- Testing: Document testing frameworks, commands, and requirements.
- Owner: Testing and Quality Assurance Lead.
- Build and deployment: Document build commands, CI/CD workflows, deployment procedures, and rollback instructions.
- Owner: Quality Owner