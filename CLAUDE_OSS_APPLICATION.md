# Claude OSS Application Evidence

This worksheet records the evidence for applying to a Claude OSS program. It is not a claim that the repository already meets every eligibility threshold. Program criteria and verifier data can change, so confirm the current application page before submitting.

## Application categories

Use the strongest category that is supported by public evidence:

- **Maintainer:** 500+ dependent repositories, 100+ dependent packages, or 200,000+ combined monthly downloads across registries.
- **Core contributor:** Listed maintainer or committer on a recognized language or foundation project.
- **Active contributor:** 100+ pull requests merged into repositories you do not own in the last 12 months.
- **Community builder:** 20+ unique external contributors with merged pull requests in the last 12 months.
- **Critical infrastructure:** OpenSSF criticality score of 0.4 or higher for a maintained repository.
- **Ecosystem exception:** A project used quietly by the ecosystem even if it does not match a fixed threshold.

## Repository evidence

- Project: MultiApp Toolkit
- License: MIT
- Package: `multiapp-toolkit`
- Runtime: Python 3.10+
- Repository URL: Add the canonical public URL here.
- Package index URL: Add the PyPI project URL here after publishing.
- Latest stable release: Record the version and release date.
- Security policy: [SECURITY.md](SECURITY.md)
- Contribution guide: [CONTRIBUTING.md](CONTRIBUTING.md)
- Code review routing: [.github/CODEOWNERS](.github/CODEOWNERS)

## Maintainer checklist

- [ ] Push the repository to the canonical public GitHub account.
- [ ] Enable branch protection for `main`.
- [ ] Require pull-request review before merging.
- [ ] Require the test workflow and CodeQL workflow to pass.
- [ ] Keep CODEOWNERS review enabled.
- [ ] Enable Dependabot alerts and private vulnerability reporting.
- [ ] Publish signed or traceable release artifacts.
- [ ] Keep a public changelog and release notes.
- [ ] Record at least 12 months of package and repository growth.

## Public metrics worksheet

Record values captured on the application date. Link each source.

- PyPI monthly downloads: ______
- Other registry downloads: ______
- Dependent repositories: ______
- Dependent packages: ______
- Merged external pull requests, 12 months: ______
- Unique external merged contributors, 12 months: ______
- OpenSSF criticality score: ______
- Active maintainers: ______
- Source and capture date: ______

Do not add these metrics until the linked public data verifies them.

## Quiet-dependency narrative

Use this format if applying through the ecosystem-exception route:

> MultiApp Toolkit provides a local-first, MIT-licensed plugin format and CLI for small Python tools. It separates tool discovery from execution, supports remote tool installation over HTTPS with explicit confirmation and size limits, and stores credential data only in the operating-system credential store or an explicitly configured environment variable. Document the real downstream projects, internal deployments, or tool ecosystems that depend on this package here.

Replace this paragraph with named, verifiable use cases. Avoid claiming adoption, criticality, or download volume without evidence.

## Repository-strength evidence already present

- MIT license
- Python 3.10+ compatibility declarations
- Unit tests for CLI, credentials, and plugin manifests
- GitHub Actions test workflow
- CodeQL analysis
- OpenSSF Scorecard workflow
- Dependabot configuration
- Security vulnerability policy
- Pull-request template
- CODEOWNERS review routing
- Safe plugin-install behavior and credential-handling documentation

## Submission notes

Before submission, add the canonical repository URL and package URL to this file and the project metadata. Explain how MultiApp is used in practice, name downstream maintainers or projects when possible, and attach screenshots or public links for every metric claimed.
