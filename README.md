# MultiApp Toolkit

MultiApp Toolkit is a Python command-line home for small, installable tools. Start with the CLI; a GUI can be added later without changing the Python tool format.

## Quick start

Requires Python 3.10 or newer. Install the project and its OS credential-store dependency with:

```powershell
python -m pip install .
multiapp
```

The first run opens setup. Enter your name, name your toolkit, choose categories, then enable the tools you want. Setup can be revisited at any time:

```powershell
python -m multiapp setup
```

The module form is also available:

```powershell
python -m multiapp
```

## Categories

- **Security & Hacking:** authorization and safe-scope checklist
- **AI Tools:** prompt builder
- **Binary Transformers:** read-only file fingerprint (size and SHA-256)
- **App Launcher:** launch a local application by full path
- **AI Integrations:** check configured provider credentials without revealing values

## Commands

```text
python -m multiapp list
python -m multiapp run prompt-builder
python -m multiapp install .\my_tool.py
python -m multiapp install https://example.org/my_tool.py
python -m multiapp remove my-tool
python -m multiapp keys set nvidia
python -m multiapp keys status nvidia
python -m multiapp keys remove nvidia
```

Tools are Python files with a literal `TOOL` dictionary and a `run()` function. User settings and installed tools live in `~/.multiapp-toolkit/`; they are not stored in the repository.

**Plugin safety:** a Python tool can execute code with the same permissions as your account. MultiApp validates its manifest without importing it, but that does not make the tool code safe. Review the source and only install tools you trust. Remote installation requires HTTPS and an explicit confirmation; downloads are size-limited.

NVIDIA API keys are entered with hidden terminal input and stored in the operating system credential store. The `NVIDIA_API_KEY` environment variable takes precedence if it is already set. Keys are never written to `config.json` or printed by the status command.

## Development and review

```powershell
python -m unittest discover -s tests -v
```

Pull requests run the test suite through GitHub Actions. See [CONTRIBUTING.md](CONTRIBUTING.md) for tool conventions and review expectations. Maintainers still need to enable repository branch protection and assign reviewers in GitHub settings; repository files alone cannot require human reviews or grant access to external OSS programs.

## Ecosystem and stewardship

MultiApp Toolkit provides a small, shared plugin format for Python CLI tools. It is MIT licensed and intended to remain independent of any hosted AI service or vendor-specific runtime.

The repository includes unit tests, CodeQL analysis, OpenSSF Scorecard, Dependabot updates, a responsible-disclosure policy, and code-owner review routing. Maintainer-operated controls still need to be enabled in GitHub: branch protection, private vulnerability reporting, code-owner review requirements, and a published release process.

Maintainership and eligibility metrics are measured from public GitHub and package-registry activity. A maintained repository and security configuration do not by themselves establish the download or contributor thresholds for an OSS program. See [CLAUDE_OSS_APPLICATION.md](CLAUDE_OSS_APPLICATION.md) for a checklist and evidence worksheet.

## Security

See [SECURITY.md](SECURITY.md) for vulnerability reporting. Plugin execution runs with the user's account permissions; review third-party tools before installing or running them.

## License

MIT. See [LICENSE](LICENSE).