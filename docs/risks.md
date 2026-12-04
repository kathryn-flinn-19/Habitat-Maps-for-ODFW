# Risks

**Objective:** ODFW wildlife experts can view and edit Oregon species range and habitat maps, from USGS GAP models and machine-learning sources, in a tool that is easy to download, run and use.

**How to read this:** L/I is likelihood/impact (High, Medium, Low), with the reason. Each risk reads as *condition → consequence*. Reviewed by the Project Manager at every sprint planning; a risk whose trigger fires becomes a GitHub issue.

**Last reviewed:** 2026-12-3, commit `e704b95`.

## Open risks

| ID | Risk | Type | L/I (why) | Owner | Response | Trigger |
|----|------|------|-----------|-------|----------|---------|
| R-3 | No tests; hydrography classes unconfirmed → wrong maps go unnoticed | Tech | H/H (nothing checks output; ODFW decides from it) | Jae | Mitigate: unit tests in CI; compare kit fox to the USGS map | No test job in CI by Sprint 3 review |
| R-5 | ODFW install rules unknown → staff may be unable to run the tool | Business | M/H (state PCs often restricted; blocks the objective) | Julie | Mitigate: ask ODFW; feed answer into R-1 | No answer 2 weeks after asking |
| R-6 | Public repo, no place for partner data → partner data reaches git or an AI tool | Business | M/H (no storage agreed; breaks charter and trust) | Jae | Mitigate: agree storage with ODFW; ignore it in git; restate the rule in `CONTRIBUTING.md` | Partner data arrives before storage is agreed |
| R-7 | CI only checks out the repo → PRs pass the required check without being tested | Tech | M/M (placeholder workflow; recoverable) | Adison | Mitigate: add a CI job that installs dependencies and imports the script; make it a required check | No real CI job by Sprint 3 review |
| R-8 | All roles rotate at end of fall → setup knowledge is lost at handoff | Team | M/M (rotation certain; costs 1–2 weeks) | Kathryn | Mitigate: each role writes a handoff note | A note is missing at last fall sprint review |
| R-10 | Public iNaturalist CSV with names, mixed licenses, unverified rows → license or accuracy problems | Business | M/M (public now; costs a takedown) | Jae | Mitigate: trim columns, research grade only, attribute | Map shared before data is trimmed |
| R-12 | Finals week before the checkpoint → planned work slips | Team | M/L (certain; costs days) | Julie | Mitigate: merge the week before finals | Checkpoint issues open at start of finals |
| R-13 | GAP data dates from 2001 → map misses land-use change | Business | L/M (current published models; local errors) | Julie | Accept: it's the source model; ML maps cover newer data. *Contingency:* propose newer land cover | ODFW asks about current land use |

## External prerequisites

| Waiting on | For | From | Asked |
|------------|-----|------|-------|
| What staff can install | R-5 | ODFW partner / IT | Start by 11/4 meeting |
| Partner-data storage; repo stays public? | R-6 | ODFW partner | Before any partner data is shared |
| Biologist review of first kit fox map | R-3 | ODFW partner | Start by 11/18 |
| Repository license | Handoff | ODFW partner, course IP terms | Start by 11/18 |
| Approval of any scope change | R-4 | Instructional team | Only if scope changes |

When something is asked, replace the start-by date with who asked and when.

## Closed

- **R-1 Undecided or heavy stack:** As of Sprint 4, tech stack decisions have been made for the frontend (Svelte), backend (Python), and data storage (user downloads; i.e., no remote database). These selections were made so that the tool can be as lightweight as possible.
- **R-2 Hard-coded data paths:** fixed in commit [8628de8](https://github.com/kathryn-flinn-19/Habitat-Maps-for-ODFW/commit/8628de85f0df330f19a436c790d5391d3d1cd63b), which was merged into `main` on 11/30.
- **R-4 Unconfirmed scope:** Scope was confirmed with Project Partner during 11/4 meeting, and the updated requirements.md doc was [merged into main on 11/8](https://github.com/kathryn-flinn-19/Habitat-Maps-for-ODFW/pull/24).
- **R-9 Manual data downloads:** As of 11/24, all required data layers can be downloaded in one go from [this zip file](https://drive.google.com/drive/u/0/folders/17yhUareEV8uK9SJkbQap_B0jqbHZdGXT). The only set-up required is unzipping the folder in the right place.
- **R-11 No gitignore file:** A gitignore file was [merged into main on 11/8](https://github.com/kathryn-flinn-19/Habitat-Maps-for-ODFW/pull/25).
- **R-14 Southwest region generation:** The script has been updated to only generate maps for Oregon. These changes were [merged into main on 11/24](https://github.com/kathryn-flinn-19/Habitat-Maps-for-ODFW/pull/30).
- **R-15 Repository access:** settled at the 10/14 partner meeting.
- **R-16 Only one person could make a map:** everyone ran the script in Sprint 1.
- **R-17 No branch protection on `main`:** enabled 10/30; PRs now need 2 approvals.
