# **RFC: Development and Production Environment Strategy** 

**Project:** Habitat Maps for ODFW (OSU CS Capstone 2026–27) **Author:** Jae, Testing & QA Lead **Status:** Proposed **Last updated:** 2026-11-22 

## **Problem and Context** 

The Oregon Department of Fish and Wildlife (ODFW) manages habitat for the state's wildlife species, and its biologists rely on maps of where each species can live. Our capstone team is building a tool that produces those maps from the U.S. Geological Survey's Gap Analysis Project (GAP) habitat models. For a given species, the tool finds every land cell that matches the model's land cover types, elevation range, water rules and known range, then draws the result with iNaturalist sightings on top. Today this is a single Python script that runs for one species and saves an image. The team plans to grow it into a web application with a Python backend and a Svelte frontend, where ODFW experts can view maps from several data sources and record annotations where they believe a map is wrong. 

The decision affects four groups of people. ODFW's wildlife experts are the end users; they are not programmers, and our requirements ask that one of them can install and launch the tool in under fifteen minutes from the README alone. ODFW's IT staff will decide where and how the finished tool runs, and they have not yet told us what they allow. Our four-person development team needs to run, test and debug the same code on Windows, macOS and Linux laptops. Finally, the capstone program grades the project through demos and checkpoints that depend on the map being reproducible on demand. 

This RFC decides how our development environment relates to the environment the tool is delivered in. Right now each teammate builds a conda environment by hand from the starter script's README, downloads several large GAP rasters from USGS ScienceBase, and unzips them into exact folder names. Nothing describes the production environment, because the team has not yet settled whether the tool ships as a hosted web app or a local install. 

The decision is needed now because the longer the team waits to establish an environment strategy, the more expensive it becomes to change. The container tooling itself is reversible; what becomes hard to reverse is code that assumes one machine, and a delivery format once ODFW's IT has approved it. Our own risk register already records the first problem: the file paths in the script point to one teammate's computer, so as far as the repository shows, only one person has produced a habitat map (risk R-5). Every new module written the same way adds more paths, ports and connection details to untangle later. 

If the team does nothing, three things follow. Setup will keep drifting between operating systems, especially for the GDAL-based libraries that rasterio and geopandas depend on, so a bug may appear on one laptop and not another. Demos will depend on whichever teammate's machine currently works. And the first time anyone runs the tool the way ODFW will run it will be at delivery, when there is the least time to fix what breaks. 

## **Options** 

Each option below is described by what it is, what it costs, and the condition under which it would be the right choice. 

### **Option A: Keep per-machine conda environments (do nothing)** 

Each developer continues to maintain their own conda environment, and the eventual delivery is packaged however ODFW asks at the end. This costs nothing now, and conda already works for the current script. Its cost is the drift described above: setup is manual, the hardcoded paths in R-5 remain, and there is no defined production environment to test against. This would be the right choice if ODFW confirms that staff will run the tool from a Python environment they already have, such as the one bundled with ArcGIS Pro, and the tool stays a local script rather than a web app. 

### **Option B: Shared remote development host** 

The team develops and tests against one shared server and database, which also hosts demos. Setup is simple for each developer because only the server needs configuring. Its cost is shared state: one teammate's experimental migration or broken branch affects everyone, and a demo can fail because of unrelated work in progress. It also needs a server the team does not currently have. This would be the right choice if the dataset were too large for laptops and the program supplied a sponsored server with an administrator. 

### **Option C: Two-tier containers** 

Every developer works inside the same container definition, following the Development Containers specification [3], with code and data mounted from their own machine. The production tier is a container image built from the same definition, packaged so it can run wherever ODFW decides. Configuration such as data directories and database addresses comes from environment variables rather than code, as the Twelve-Factor App recommends [1]. This costs the team time to learn container tooling, and container file sharing on Windows and macOS must be checked against our large raster files. Its main gap is that nothing runs the production image against the full dataset before delivery. This would be the right choice if no demo or release depended on full-scale behavior. 

### **Option D: Two-tier containers with a temporary pre-delivery environment** 

This is Option C plus one step: before each partner demo or release, the team starts the production image on a machine with the full Oregon dataset, runs a fixed set of checks, and shuts it down afterward. This follows the pattern of temporary environments that hosting platforms create for each change and remove when it merges [5], scaled down to a manual step at each milestone. It costs a few hours per milestone and access to a machine with enough disk and memory for the GAP rasters, which can be a teammate's laptop. This would be the right choice when releases are few and scheduled, as they are in a capstone. 

### **Option E: Permanent three-tier environment** 

The team runs local containers, a permanent staging server with production-scale data, and the production host. This gives the closest match to production at all times, which is what Twelve-Factor's dev/prod parity principle aims for [2]. Its cost is ongoing hosting fees, credentials and maintenance, and no one on 

the team has operations experience or time budgeted for it. This would be the right choice if ODFW hosted the tool and deployed changes continuously, or if several users depended on staging being up. 

## **Analysis** 

The options differ most on two questions: whether every developer and the delivery run the same environment, and whether the delivered build has been run against real data before ODFW sees it. The table compares all five. 

|**Dimension**|**A: Conda**|**B: Shared**<br>**host**|<br>**C: Two-**<br>**tier**|**D: Two-tier +**<br>**temporary**|**E: Three-**<br>**tier**|
|---|---|---|---|---|---|
|Same setup on every OS|No|Yes (one<br>host)|Yes|Yes|Yes|
|Delivered build run on full<br>data before release|No|Partly|No|Yes, each milestone|Yes,<br>always|
|Ongoing cost and<br>maintenance|None|Server and<br>admin|Low|Low, plus a few hours<br>per milestone|<br>High|
|Isolation between<br>developers|Yes|No|Yes|Yes|Yes|
|Fit for a four-person student<br>team|<br>Works now,<br>degrades|Poor|Good|Good|Too heavy|



On maintainability, Options C through E remove the setup drift that Option A leaves in place. A container definition is a file in the repository, reviewed like code, so a dependency change reaches everyone at once instead of through a README edit that each person applies by hand. Storing configuration in the environment [1] is what removes the R-5 problem: a data path becomes a setting each machine supplies, not a string in the script. 

On complexity and cost, Option B and Option E both add a server the team must run. Option B also undoes isolation, which matters once the app stores annotations, because a test that writes bad annotations to the shared store affects every developer. Option E buys constant parity with ongoing work the team cannot staff. 

On performance, our evidence is thin and we say so. The GAP rasters are large, and we have not yet measured how long the pipeline takes inside a container on Windows or macOS compared with native conda. That measurement is part of the verification plan, and it is the main thing that could change this recommendation. 

On real data, our first draft claimed development would use only synthetic data. That was wrong. The GAP rasters and the iNaturalist sightings are public, and the team already develops against them. The only confidential data is the experts' annotations, which must stay out of the repository and out of tests. So the gap Option C leaves is not real data in general; it is the delivered build running at full scale. Option D closes that gap at the moments that matter, demos and releases, for a cost the team can carry. 

On security, all containerized options keep annotations out of shared infrastructure until production, and a secrets scanner such as gitleaks [6] can stop credentials from being committed. 

## **Recommendation and Verification Plan** 

We recommend Option D: two-tier containers, with a temporary pre-delivery run of the production image before each partner demo and release. The development container and the production image are built from the same definition, and every path, address and credential is read from environment variables, with defaults documented in a committed .env.example file. 

We will know the decision worked if it passes five checks. 

First, onboarding. A teammate who clones the repository runs one command and has the app working against the fixture dataset within ten minutes, not counting the optional full-data download. As QA lead, I will run this check on Windows, macOS and Linux at each sprint milestone and record the time and any failures in the milestone notes. 

Second, continuous integration. On every pull request, CI builds the image and runs the pytest suite inside it against a small fixture: a clipped corner of the public GAP rasters, committed under tests/fixtures/. This is a change from today, when tests run only on developers' laptops because the full data is not in the repository. Making this a required check closes risk R-7, which notes that CI currently only checks out the code. 

Third, configuration. A CI step runs gitleaks to block committed secrets, and a second check fails the build if source files contain absolute paths such as C:\, /Users/ or /home/. Addresses like localhost may appear only in .env.example, never in source. 

Fourth, parity. Before the team adopts the container, it runs the kit fox pipeline both in native conda and in the container on the same data. The two runs must produce the same count of habitat cells. If they differ, the container is not yet a faithful copy of the current environment. 

Fifth, pre-delivery. Before each demo or release, the team runs the production image against the full Oregon dataset and confirms that the kit fox map renders and matches the parity count. We will also time it against our target of a species map rendering in under three seconds on a typical ODFW laptop. If container runs are much slower than native on Windows or macOS, we will revisit Option A for the localinstall case. 

## **Constraints** 

**Licensing.** Docker Desktop, the most common way to run containers on Windows and macOS, is free for education and small businesses but requires a paid subscription for government entities and larger organizations [4]. Students may use it for development, but our delivery cannot require ODFW, a state 

agency, to install Docker Desktop. The production instructions will use an open-source runtime such as Podman [7], and the team will test the image under it before release. 

**Data use.** The GAP models are public USGS data and can be clipped into test fixtures. iNaturalist observations carry per-record Creative Commons licenses that require attribution, so the fixture will either exclude them or keep their attribution. Expert annotations are ODFW client data. Under our team charter they are never committed, used as fixtures or entered into AI tools; tests use synthetic annotations only. 

**Partner hosting.** ODFW has not yet given us hosting rules or told us what staff can install (risks R-4 and C-5). Because the production tier is a standard container image, it can run on a server, a cloud host or a laptop. But if staff cannot install any container runtime, a local install would need a different package, and that would reopen Option A for delivery while containers remain the development standard. 

**Installability.** Our requirement that a non-programmer can install the tool in fifteen minutes applies to the delivered form, not to development. The pre-delivery check is where we will test that. 

## **Delegation and Validation** 

I approached this decision in three ways: by researching environment options and their tradeoffs, restructuring the first draft into prose and revising sections in response to peer and instructor feedback, and verifying Docker Desktop's current license terms. I did not hand off the recommendation or the project facts. 

These checks made that reasonable. I compared every project claim against our repository: the hardcoded paths in R-5, the CI gap in R-7, the installability requirement, and the confidentiality rule for annotations. I opened each reference and confirmed it says what this RFC cites it for. I stopped and validated the result myself at three points. The first was the problem framing, which I checked against our current conda setup and risk register. The second was the verification plan, because as QA lead I will run those checks. The third was the licensing constraint, which I confirmed on Docker's own license page. 

## **Decision** 

**Not yet decided.** The team has not committed to an environment strategy. Development currently uses per-machine conda environments (Option A). This RFC proposes Option D. The decision depends on two answers still pending: whether the tool ships as a hosted web app or a local install, and what ODFW's IT allows staff to install. When the team decides, this section and the Status line will be updated, and the file will remain the record of the decision. 

## **References** 

- [1] A. Wiggins, "III. Config," _The Twelve-Factor App_ . https://12factor.net/config 

- [2] A. Wiggins, "X. Dev/prod parity," _The Twelve-Factor App_ . https://12factor.net/dev-prod-parity 

- [3] Development Containers, "Development Containers specification." https://containers.dev/ 

- [4] Docker Inc., "Docker Desktop license agreement," Docker Docs. https://docs.docker.com/subscription/desktop-license/ 

[5] Heroku, "Review Apps," Heroku Dev Center. https://devcenter.heroku.com/articles/githubintegration-review-apps 

[6] Gitleaks, "gitleaks," GitHub. https://github.com/gitleaks/gitleaks 

[7] Podman, "Podman." https://podman.io/ 

Project sources (team repository, not public): docs/risks.md (R-4, R-5, R-7), docs/requirements.md (NFR-3, NFR-4, C-1, C-5), starter_script/README.md. 


