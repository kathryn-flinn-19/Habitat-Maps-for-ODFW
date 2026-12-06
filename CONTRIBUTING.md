# Contributing Guide
This guide explains how to set up the project, contribute code, test changes, review pull requests,
and release updates. All contributions should follow the team's Definition of Done and project
standards.

## Code of Conduct
All team members are expected to treat one another respectfully, listen to different perspectives,
and allow everyone the opportunity to contribute. Disagreements should be handled
constructively and in good faith.
If a conflict arises, team members should first attempt to discuss the issue privately. If the issue
cannot be resolved, the team should seek guidance from the professor or instructional team.

## Getting Started
Setup instructions can be found in [README.md](./README.md#quickstart).

Before contributing, team members should:
- Obtain access to the project repository and required development tools.
- Follow the setup instructions in the project README.
- Configure any required environment variables or local settings.
- Verify that the application runs locally before making changes.

Never commit passwords, API keys, access tokens, or other sensitive information to the
repository.

## Branching & Workflow
The team will use GitHub to manage code contributions and coordinate development. 

Our general workflow is:
- Start by reviewing or receiving an assigned issue.
- Create a separate branch for the issue or feature being worked on.
    - Note: keep branches focused on a single issue or related set of changes.
    - Please format branch names like so: `<GH username>/<change being worked on or relevant Project Board issue number>`
- Implement the changes and test them locally.
- Commit the changes with descriptive commit messages.
- Open a pull request for review.
- Address reviewer feedback and ensure all required checks pass before merging.

Do not commit directly to the default branch. All code must be reviewed before it may be merged into the default branch, so as to keep the codebase clean and functionally correct.

## Issues & Planning
This repository's [Project Board](https://github.com/users/kathryn-flinn-19/projects/6) will be used to track tasks, bugs, and feature requests, with additional planning coordinated through the team's agreed-upon tools.
Issues should include:
- A clear title and description.
- The problem being addressed or the intended outcome.
- Relevant requirements and acceptance criteria.
- Any useful supporting information, screenshots, or reproduction steps.
- An assigned team member and priority when applicable.
Team members should communicate about task progress and blockers through Discord. Work that affects project architecture, tooling, or other team members should be discussed with the group before implementation.

## Commit Messages
Commit messages should be concise and descriptive, explaining what changed.

## Code Style, Linting & Formatting
All code should follow the formatting and style conventions established by the project. Team
members should check existing code and project configuration before introducing new patterns. Code formatting is determined by the Ruff linter and formatter.

Before submitting a pull request:
- Format and lint the changed code by calling `ruff check` in your local environment.
- Resolve warnings and errors introduced by the changes.
- Keep changes focused and avoid unrelated modifications.

## Testing
Contributors are responsible for testing their changes before submitting a pull request. Testing
commands can be found in the [README.md](./README.md#5-testing). Depending on the change, different tests are required:
- Unit tests
- Integration tests
- End-to-end tests

New functionality should include appropriate tests. Bug fixes should include regression tests when practical to prevent an issue from reoccurring. Document all tests added/updated in the pull requests, or reasoning if that is not possible.

Pytest is the framework used for the team's tests; all tests should be placed in `starter_script/tests`, in a file indicating the general category of tests being run. Make sure to include comments indicating what is being tested in each test file, and what species / layer data (if any) is needed to run that test file.

## Definition of Done
A contribution is considered complete when:
- The implementation meets the issue's requirements and acceptance criteria.
- The contributor understands and can explain the code they submit.
- Appropriate tests have been added or updated and pass.
- Formatting and linting checks pass when configured.
- Relevant documentation has been updated.
- The pull request has received the required review and approval.
- All required CI checks pass before merging.
The team will identify the specific CI jobs and required checks once the repository pipeline is
configured. CI jobs are owned by the Quality Owner, while tests are owned by the Testing and
Quality Assurance Lead. Additionally, the Documentation Manager is responsible for confirming
the completeness of code documentation before any changes are merged.

## Contribution Norm
Every team member is expected to contribute at least one piece of accepted work per sprint.
Contributions may include code, tests, documentation, bug fixes, or other agreed-upon project
work.
Project work should be tracked through the team's issue tracker, with code and documentation
stored in the appropriate repository locations. Work involving the project partner's systems
should follow the partner's established processes.
Accepted work must meet the relevant requirements, be documented when necessary, and
receive the required review or approval. Team members should communicate early if they
encounter blockers or anticipate difficulty completing an assigned task.

## Pull Requests & Reviews
All changes should be submitted through pull requests. Please run `ruff check` on your code before turning it into a PR to prevent messy commits.

Pull requests should include:
- A descriptive title and summary of the changes.
- A reference to the associated issue, when applicable.
- A description of how the changes were tested.
- Screenshots or other supporting evidence when useful.
- Any relevant documentation updates or known limitations.

Reviewers should verify that the changes meet the requirements, are understandable, follow project conventions, and include appropriate tests. Reviewers should provide constructive feedback, and authors should address requested changes before merging.

Direct pushes to main are not allowed, and thus, all changes must be approved through a PR. Two approvals are required for a PR to merge; however, note that any review requesting changes will block a merge until that review has been changed to an approval. The [CI/CD section](#cicd) indicates the tests that run on PRs into main.

When merging a PR, opt to use the squash-merge method when possible, especially if your PR included several rounds of revision. This is necessary to keep the main branch's commit history clean and easy to understand.

## CI/CD
The team will use the repository's configured continuous integration and deployment pipeline to
automate applicable checks and support reliable releases.

As of the end of Fall term, the CI job that runs on every PR does the following:
- Check out the repo and install python and other script dependencies
- Run the Ruff linter to check for formatting issues
- Compile the python code to make sure there are no syntax errors
- Run `test_script_functionality.py` to make sure any script changes did not break the logic of the script's map layer generation and combination.

Contributors should verify that required CI checks pass before merging. If a check fails, review
its logs, resolve the issue, and rerun the checks. Do not bypass required checks without team
agreement.

The Quality Owner is responsible for maintaining the health of the repository, managing the CI
pipeline, and overseeing deployments and rollbacks.

## Security & Secrets
Security and confidentiality must be considered throughout development.
Contributors must:
- Never commit credentials, API keys, tokens, or other secrets.
- Use approved environment variables or secret-management mechanisms for sensitive configuration.
- Avoid including confidential project or partner information in public documentation or external tools.
- Keep dependencies up to date according to the project's agreed-upon process.
- Report suspected vulnerabilities or accidental exposure of sensitive information to the team promptly.
- Do not publish details of a suspected vulnerability publicly before coordinating with the team and project partner.

## Documentation Expectations
Documentation should be updated alongside code changes so that the project remains
understandable and maintainable.

Depending on the change, contributors should update:
- The README and setup instructions.
- Relevant technical documentation.
- API documentation or usage instructions.
- Tests and test instructions.
- Architecture Decision Records (ADRs) for significant technical decisions.
- Meeting notes or other project records when applicable.
- Code should be readable, with comments and docstrings used where they clarify non-obvious behavior or important implementation decisions.

Significant decisions affecting project architecture, tooling, or project-wide functionality should
be documented. Meeting summaries and project documentation should be uploaded to the team's
agreed-upon repository or shared folder. If external resources or AI-generated code are used, cite
them appropriately and ensure that the contributor understands the code before integrating it.

## Release Process
The Quality Owner is responsible for overseeing releases, managing deployments, and coordinating rollbacks when necessary. Since our project will be locally hosted by users, it does not have a traditional deployment process; rather, deployment here will simply refer to when changes are merged into main. Any changes to this deployment process will be documented below.

Before a release:
- Confirm that the changes meet the Definition of Done.
- Verify that required tests and CI checks pass.
- Ensure relevant documentation is current.
- Obtain any required approvals.
- Follow the agreed-upon deployment procedure.

If a release introduces a significant issue, the Quality Owner will coordinate a rollback to a
previous working release when necessary. Again, since deployment here refers to merging into main, rollbacks simply mean reverting changes that have been merged into main. This can be done by clicking `revert` at the bottom of a merged PR. 

Release notes and documentation should record relevant changes. Project-wide changes affecting scope, direction, or major functionality must be discussed with the project partner and receive the required approval before implementation or release.

## Support & Contact
For day-to-day questions, task coordination, and blockers, use the team's Discord server. Team
members should respond to direct Discord questions within 24 hours. General questions directed
to the team should receive a response within 72 hours. If a direct question receives no response
within 24 hours, another message may be sent. If there is still no response 48 hours after the
follow-up, contact the TA or instructional team. For repository access, development setup, or CI
issues, contact the appropriate team member or Quality Owner. For project-wide questions or
decisions, coordinate with the Project Manager and project partner as appropriate.