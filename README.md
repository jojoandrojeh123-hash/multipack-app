<<<<<<< HEAD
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
=======
# 📥 Universal Media Downloader

> Download videos and audio from YouTube, Facebook, Instagram, TikTok, Twitter and 1000+ other sites — with a clean desktop GUI, no terminal needed.

**Part of:** [Multipack App](https://github.com/jojoandrojeh123-hash/multipack-app)  
**Developer:** [jojoandrojeh123-hash](https://github.com/jojoandrojeh123-hash) · [Jonathan1005Magdy](https://github.com/Jonathan1005Magdy)  
**Platform:** Windows 10 / 11 (64-bit)  
**License:** MIT

---

## ⬇️ Download

| Version | Size |
|---------|------|
| [Universal Media Downloader.exe](https://your-netlify-url.netlify.app) | ~140 MB |

> Just download and run — no Python, no pip, no terminal required.

---

## ✨ Features

- **1000+ supported sites** — YouTube, Facebook, Instagram, TikTok, Twitter, Twitch, SoundCloud and more via yt-dlp
- **3 quality modes** — Highest quality, Standard (720p), MP3 audio only
- **Playlist support** — detects playlist URLs and auto-numbers files
- **FFmpeg bundled** — no separate install needed for stream merging
- **Chakra JS engine** — bypasses YouTube's JS signature protection
- **MP3 extraction** — exports audio at 192kbps
- **Real-time progress** — live speed and ETA display during download
- **Folder picker** — choose exactly where files are saved each time
- **Non-blocking UI** — downloads run in background, UI stays responsive

---

## 🚀 Getting Started

### 1. Download the app

Download `UniversalMediaDownloader.exe` from the link above.

### 2. Run it

Double-click the `.exe` to launch. No installation needed.

> **Windows SmartScreen warning?** Click **"More info"** → **"Run anyway"**. This appears because the app isn't code-signed, not because it's harmful.

### 3. Paste a URL and download

1. Copy any video or playlist URL
2. Paste it into the URL field
3. Select your preferred quality
4. Click **Download Media**
5. Choose your save folder when prompted

---

## 🌐 Supported Sites

Any site supported by `yt-dlp` works — here are the most popular:

| Site | Videos | Playlists | Audio |
|------|--------|-----------|-------|
| YouTube | ✅ | ✅ | ✅ |
| Instagram | ✅ | ✅ | ✅ |
| TikTok | ✅ | ✅ | ✅ |
| Facebook | ✅ | — | ✅ |
| Twitter / X | ✅ | — | ✅ |
| Twitch | ✅ | — | ✅ |
| SoundCloud | ✅ | ✅ | ✅ |
| Vimeo | ✅ | ✅ | ✅ |
| Reddit | ✅ | — | ✅ |
| 1000+ more | ✅ | varies | ✅ |

---

## 🎛️ Quality Options

| Option | What it downloads |
|--------|-------------------|
| **Highest Quality Video** | Best video + best audio merged via FFmpeg |
| **Standard Quality (Faster)** | Up to 720p — smaller file, faster download |
| **MP3 Audio Only** | Extracts audio as 192kbps MP3 |

---

## 📁 Output File Naming

| URL type | Filename format |
|----------|----------------|
| Single video | `Video Title.mp4` |
| Playlist | `01 - Video Title.mp4`, `02 - Video Title.mp4`, ... |

---

## 💻 System Requirements

| Requirement | Minimum |
|-------------|---------|
| OS | Windows 10 / 11 (64-bit) |
| RAM | 2 GB |
| Disk | ~50 MB for the app + space for downloaded files |
| Internet | Required for downloading media |

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| UI | [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) |
| Download engine | [yt-dlp](https://github.com/yt-dlp/yt-dlp) |
| Media processing | [FFmpeg](https://ffmpeg.org) |
| JS bypass | Chakra JS engine |
| Packaging | [PyInstaller](https://pyinstaller.org) |
| Icon | Generated with [Google Gemini](https://gemini.google.com) |

---

## ⚠️ Legal Notice

This tool is intended for downloading content you have the right to download — such as your own uploads, Creative Commons content, or content explicitly permitted for download. Respect copyright law and the terms of service of each platform.

---

## 📄 License

MIT — free to use, modify, and distribute.

---

*Part of [Multipack App](https://github.com/jojoandrojeh123-hash/multipack-app) · Made by [jojoandrojeh123-hash](https://github.com/jojoandrojeh123-hash) · [Jonathan1005Magdy](https://github.com/Jonathan1005Magdy)*
>>>>>>> 1071ac2ee0d140e81b8c3b4323d0b95c6273dce0
