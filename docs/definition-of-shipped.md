# Definition of Shipped: Habitat Maps for ODFW

**Team:** Julia Feldhousen, Adison Daegett, Kathryn Flinn, Jae Grunwald | **Project partner:** Logan Sizemore, Oregon Department of Fish and Wildlife (ODFW) | **Version:** 1.0 (Draft) | **Date:** December 6, 2026

## 1. What Shipped Means Here

For this project, shipped means that we have developed a functional, locally hosted web application that allows ODFW wildlife experts to independently generate, view, edit, and export species habitat maps. The application will be easy to download, install, and use, with documentation available to guide users through the installation process and the functionality of the tool.

At a minimum, the application will satisfy all functional requirements designated as Must in `requirements.md`. This includes generating habitat maps from multiple data layers, toggling individual data layers, editing the HUCs included in range maps, editing and exporting deductive rulesets, regenerating maps using updated rulesets, and searching for supported species.

Our intended outcome is to deliver a functional application that has been tested and evaluated by its intended users at ODFW. The application, source code, setup instructions, user documentation, and required data download instructions will be available for ODFW at the completion of the project. Because the application is intended to be hosted locally by users, shipping does not require deployment.

## 2. Success Metrics

| Metric | Target | How measured / instrumented | Instrumentation live by |
| --- | --- | --- | --- |
| Accuracy of generated habitat maps | 0 incorrect intersections of included data layers across the test suite | Automated tests integrated into GitHub Actions will compare generated map data against expected results. Selected maps will also be compared against existing USGS habitat maps. | Winter Week 3 |
| Successful completion of core user tasks | 100% of defined core tasks completed without instruction outside the provided documentation | During real-user testing sessions, team members will record task completion, errors, and whether additional assistance was required. Tasks will include generating maps, editing range maps, and editing and exporting rulesets. | Before winter real-user sessions |
| Amount of data required to use the application | Less than 10 GB | Measure the total size of required data downloads and verify during installation testing that no additional required datasets cause the application to exceed this limit. | Winter Week 3 |

## 3. Prerequisites and Lead Times

| Prerequisite | Estimated lead time | Owner | Start by | Status |
| --- | --- | --- | --- | --- |
| Recruitment of external experts to review and validate habitat models | 4–6 weeks | Project team and project partner | December 2026 | Not started |
| Complete and finalize the list of desired supported species | 1–2 weeks | Project partner | December 2026 | In progress |
| Project partner agreement on the Definition of Shipped | 1–2 weeks | Project team and project partner | December 2026 | Pending approval |

## 4. User Access Plan

The intended users of this application are ODFW wildlife experts who work with habitat and range maps. These users have the expertise needed to evaluate the accuracy of the generated maps and the usability of the application.

We will coordinate with our project partner through our project meetings to identify and recruit ODFW wildlife experts for user acceptance testing winter term. We aim to recruit at least two users, subject to availability.

During these sessions, users will be asked to install and launch the application, generate a habitat map, edit a range map, edit a deductive ruleset, and export a final map. Team members will document task completion, technical issues, usability concerns, and feedback. This feedback will be used to prioritize final improvements and adjustments for the remainder of the project.

## 5. Partner Agreement

The scope and requirements of the project were confirmed with our project partner, Logan Sizemore, during our November 4, 2026 meeting. The resulting requirements were [merged into the main branch on November 8, 2026](https://github.com/kathryn-flinn-19/Habitat-Maps-for-ODFW/pull/24).

Our project partner also agreed that the focus of fall term would be on design and architecture rather than deployment.

This Definition of Shipped is currently a draft and will be reviewed with our project partner. Confirmation of the definition, outcome level, and success metrics will be documented here by Winter Week 3.

**Partner agreement status:** Pending.