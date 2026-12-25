<div align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg" />
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero.svg" />
    <img src="assets/hero.svg" alt="RushByte Labs — independent software studio" width="100%" />
  </picture>

  <p>
    <strong>Independent software studio building complete desktop applications, games and local-first tools for Windows.</strong><br />
    Product design, interface, application architecture, packaging and release — handled end to end under one roof.
  </p>

  <p>
    <img alt="Products: 8" src="https://img.shields.io/badge/products-8-0EA5E9?style=flat-square" />
    <img alt="Releases: 8 × v1.0.0" src="https://img.shields.io/badge/releases-8%20%C3%97%20v1.0.0-6366F1?style=flat-square" />
    <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-22C55E?style=flat-square" /></a>
    <img alt="Platform: Windows x64 and web" src="https://img.shields.io/badge/platform-Windows%20x64%20%2B%20web-64748B?style=flat-square" />
    <a href="https://www.youtube.com/@RushByteLabs"><img alt="YouTube: @RushByteLabs" src="https://img.shields.io/badge/YouTube-@RushByteLabs-FF0033?style=flat-square&logo=youtube&logoColor=white" /></a>
  </p>

  <p>
    <a href="#about">About</a> &nbsp;·&nbsp;
    <a href="#products">Products</a> &nbsp;·&nbsp;
    <a href="#capabilities">Capabilities</a> &nbsp;·&nbsp;
    <a href="#engineering">Engineering</a> &nbsp;·&nbsp;
    <a href="#open-source">Open source</a> &nbsp;·&nbsp;
    <a href="#releases">Releases</a> &nbsp;·&nbsp;
    <a href="#studio-snapshot">Snapshot</a> &nbsp;·&nbsp;
    <a href="#contact">Contact</a>
  </p>
</div>

<p align="center"><sub><strong>CHANNEL INTRO</strong> &nbsp;·&nbsp; 22.5 s &nbsp;·&nbsp; 8 open-source products &nbsp;·&nbsp; 1080p60</sub></p>

https://github.com/user-attachments/assets/38ac077f-b531-4907-ad0b-852b86715c4a

---

## About

**RushByte Labs** is an independent software studio. We design, engineer, package and release finished software products — the kind that ship with a real Windows installer, offline-capable data, documentation, release notes and a public repository, not just a demo.

Everything here is built around one idea: the last 10% of a product is what people actually experience. So every release ships as a real Windows build — an installer wizard or a portable executable — with persistent local data, polished input handling and a README someone can follow from download to first launch.

| | |
| --- | --- |
| **Studio** | Independent software studio — design, engineering and release handled in-house |
| **Products** | 8 shipped applications: 2 arcade racers, 1 idle game, 1 card game, 1 3D city-exploration experience, 1 game launcher, 1 engineering calculator and 1 video downloader |
| **Platforms** | Windows 10/11 x64 desktop, plus browser editions where noted |
| **Licensing** | All 8 products are open source under the MIT License |
| **Current release line** | Every product has shipped **v1.0.0** between 18 and 22 December 2026 |
| **Toolbox** | TypeScript, React 19, Tailwind CSS 4, Vite, Electron, Three.js, Canvas 2D, Python, pywebview, Inno Setup 6 |

---

## Products

Every product is a finished, versioned release — open source, documented with screenshots, and available as a Windows x64 build. Screenshots link to the source; release links go straight to downloads.

<table>
  <tr>
    <td width="200" valign="top"><a href="https://github.com/rushbytelabs/block-clicker"><img src="assets/projects/block-clicker.png" alt="Block Clicker — Mining Deck dashboard" width="200" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/block-clicker"><strong>Block Clicker</strong></a> <sub>v1.0.0</sub><br />
      <sub>Idle block-mining game for desktop and web — bulk rebirths, 40 pets across 6 rarities, 14 worlds, boosts, Ascension, offline earnings and crash-safe local saves.</sub><br /><br />
      <sub><strong>React 19 · TypeScript · Tailwind CSS 4 · Electron · Inno Setup</strong></sub>
    </td>
    <td width="150" valign="top"><sub><a href="https://github.com/rushbytelabs/block-clicker/releases/latest"><strong>Download v1.0.0</strong></a><br />78.0 MB · Windows x64<br />Inno Setup installer</sub></td>
  </tr>
  <tr>
    <td valign="top"><a href="https://github.com/rushbytelabs/aether-launcher"><img src="assets/projects/aether-launcher.png" alt="Aether Launcher — Home dashboard" width="200" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/aether-launcher"><strong>Aether Launcher</strong></a> <sub>v1.0.0</sub><br />
      <sub>Glassmorphism Minecraft launcher — offline accounts, one-click Fabric, Modrinth browser, per-version Java with bundled Temurin JRE 25, ZIP world backups, system optimizer and three themes.</sub><br /><br />
      <sub><strong>Python · pywebview · JavaScript · Inno Setup</strong></sub>
    </td>
    <td valign="top"><sub><a href="https://github.com/rushbytelabs/aether-launcher/releases/latest"><strong>Download v1.0.0</strong></a><br />53.5 MB · Windows x64<br />Inno Setup installer</sub></td>
  </tr>
  <tr>
    <td valign="top"><a href="https://github.com/rushbytelabs/coast-rush"><img src="assets/projects/coast-rush.png" alt="Coast Rush — Pacific Highway menu" width="200" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/coast-rush"><strong>Coast Rush</strong></a> <sub>v1.0.0</sub><br />
      <sub>2.4 km Pacific Highway arcade racer — Solo time trial, split-screen Duel and overhead Classic modes; 120 Hz driving model, Three.js bloom and fully synthesised Web Audio sound.</sub><br /><br />
      <sub><strong>TypeScript · Three.js · Web Audio · Electron · Inno Setup</strong></sub>
    </td>
    <td valign="top"><sub><a href="https://github.com/rushbytelabs/coast-rush/releases/latest"><strong>Download v1.0.0</strong></a><br />111.9 MB · Windows x64<br />Inno Setup installer</sub></td>
  </tr>
  <tr>
    <td valign="top"><a href="https://github.com/rushbytelabs/neo-tokyo-2099"><img src="assets/projects/neo-tokyo-2099.jpg" alt="Neo Tokyo 2099 — title screen" width="200" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/neo-tokyo-2099"><strong>Neo Tokyo 2099</strong></a> <sub>v1.0.0</sub><br />
      <sub>Neon cyberpunk city to explore in 3D — six districts, animated traffic, rain and wet-street reflections, weather and time presets, city-map transit, desktop and touch controls; plays offline.</sub><br /><br />
      <sub><strong>Three.js · React 19 · TypeScript · Electron</strong></sub>
    </td>
    <td valign="top"><sub><a href="https://github.com/rushbytelabs/neo-tokyo-2099/releases/latest"><strong>Download v1.0.0</strong></a><br />112.2 MB · Windows x64<br />Installer + SHA-256</sub></td>
  </tr>
  <tr>
    <td valign="top"><a href="https://github.com/rushbytelabs/anygrab-pro"><img src="assets/projects/anygrab-pro.png" alt="AnyGrab Pro — Discover screen" width="200" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/anygrab-pro"><strong>AnyGrab Pro</strong></a> <sub>v1.0.0</sub><br />
      <sub>Local-first video downloader — yt-dlp + FFmpeg engine, named sites plus generic page discovery, quality and container choice, 32 fragments, 6 concurrent downloads, browser cookies and post-processing.</sub><br /><br />
      <sub><strong>React 19 · TypeScript · Tailwind CSS 4 · Electron · yt-dlp · FFmpeg</strong></sub>
    </td>
    <td valign="top"><sub><a href="https://github.com/rushbytelabs/anygrab-pro/releases/latest"><strong>Download v1.0.0</strong></a><br />172.0 MB · Windows x64<br />Inno Setup installer</sub></td>
  </tr>
  <tr>
    <td valign="top"><a href="https://github.com/rushbytelabs/advanced-tauri-react-calculator"><img src="assets/projects/supercalc-ultra.png" alt="SuperCalc Ultra — Scientific mode" width="200" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/advanced-tauri-react-calculator"><strong>SuperCalc Ultra</strong></a> <sub>v1.0.0</sub><br />
      <sub>Engineering calculator — 64-digit BigNumber precision across scientific, standard, programmer (native BigInt), unit conversion, graphing and matrix modes, with persistent shared history.</sub><br /><br />
      <sub><strong>React 19 · TypeScript · Tailwind CSS 4 · mathjs · Electron · Inno Setup</strong></sub>
    </td>
    <td valign="top"><sub><a href="https://github.com/rushbytelabs/advanced-tauri-react-calculator/releases/latest"><strong>Download v1.0.0</strong></a><br />107.2 MB · Windows x64<br />Inno Setup installer</sub></td>
  </tr>
  <tr>
    <td valign="top"><a href="https://github.com/rushbytelabs/ridge-rush"><img src="assets/projects/ridge-rush.png" alt="Ridge Rush — gameplay" width="200" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/ridge-rush"><strong>Ridge Rush</strong></a> <sub>v1.0.0</sub><br />
      <sub>Physics-driven hill-climb racer on a native Canvas 2D renderer — procedural mountains, fuel economy, coin pickups, personal bests, synthesised audio, keyboard and touch pedals.</sub><br /><br />
      <sub><strong>React 19 · TypeScript · Canvas 2D · Web Audio · Electron</strong></sub>
    </td>
    <td valign="top"><sub><a href="https://github.com/rushbytelabs/ridge-rush/releases/latest"><strong>Download v1.0.0</strong></a><br />90.1 MB · Windows x64<br />Portable executable</sub></td>
  </tr>
  <tr>
    <td valign="top"><a href="https://github.com/rushbytelabs/get-away-bhabhi"><img src="assets/projects/get-away-bhabhi.jpg" alt="Get Away (Bhabhi) — your turn at the table" width="200" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/get-away-bhabhi"><strong>Get Away (Bhabhi)</strong></a> <sub>v1.0.0</sub><br />
      <sub>Classic Indian shedding card game for 3–8 players — faithful rules (Thoku, Maaf, endgame), card-counting bots, emoji reactions, synthesised audio, stats and a live hint button.</sub><br /><br />
      <sub><strong>React 19 · TypeScript · Tailwind CSS 4 · Web Audio · Electron · Inno Setup</strong></sub>
    </td>
    <td valign="top"><sub><a href="https://github.com/rushbytelabs/get-away-bhabhi/releases/latest"><strong>Download v1.0.0</strong></a><br />106.9 MB · Windows x64<br />Inno Setup installer</sub></td>
  </tr>
</table>

<p>
  <sub>Every product is MIT-licensed and documented in its own repository with feature docs, screenshots, tech stack, build-from-source steps and changelog. New releases are published through GitHub Releases.</sub>
</p>

---

## Capabilities

<table>
  <tr>
    <td width="50%" valign="top">
      <strong>Desktop applications</strong><br /><br />
      <sub>Full-window React 19 + TypeScript applications inside hardened Electron shells — packaged as branded Inno Setup 6 installers or single-file portable executables.</sub>
    </td>
    <td width="50%" valign="top">
      <strong>Games &amp; real-time 3D</strong><br /><br />
      <sub>Three.js city and racing scenes, a Canvas 2D physics renderer, fixed-step arcade driving, procedural terrain and fully synthesised Web Audio soundtracks.</sub>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <strong>Launchers &amp; local-first tools</strong><br /><br />
      <sub>A Python + pywebview Minecraft launcher with Mojang, Fabric and Modrinth integration, and a yt-dlp + FFmpeg download engine that runs entirely on localhost.</sub>
    </td>
    <td valign="top">
      <strong>Interface engineering</strong><br /><br />
      <sub>Dark, light and AMOLED themes, Tailwind CSS 4 design systems, keyboard and touch input, reduced-motion support, and layouts that adapt from narrow windows to eight-player card tables.</sub>
    </td>
  </tr>
</table>
---

## Engineering

<table>
  <tr>
    <td width="26%" valign="top"><strong>Local-first data</strong></td>
    <td>Game saves, settings, histories and libraries live on the user's machine — <code>localStorage</code>, <code>%APPDATA%</code> or an offline profile — rather than behind a hosted backend.</td>
  </tr>
  <tr>
    <td valign="top"><strong>Precision where it counts</strong></td>
    <td>SuperCalc Ultra computes at 64-digit precision with <code>mathjs</code> BigNumber and exact 64-bit integer maths with native <code>BigInt</code>; Aether Launcher verifies downloaded files against SHA-1 hashes (enabled by default, with a setting to toggle).</td>
  </tr>
  <tr>
    <td valign="top"><strong>Real engines, not wrappers</strong></td>
    <td>Coast Rush and Neo Tokyo 2099 render with Three.js; Ridge Rush draws on a native Canvas 2D renderer; Ridge Rush, Get Away (Bhabhi) and Coast Rush synthesise their sound through the Web Audio API — no audio files.</td>
  </tr>
  <tr>
    <td valign="top"><strong>Interface &amp; accessibility</strong></td>
    <td>Reduced-motion support in six products, theme switching where it fits (dark, light, AMOLED), keyboard and mouse controls across the lineup, touch inputs where noted, and responsive layouts from narrow windows to eight-player card tables.</td>
  </tr>
  <tr>
    <td valign="top"><strong>Open source throughout</strong></td>
    <td>All eight products are MIT-licensed with public source, issue tracking and full release history on GitHub.</td>
  </tr>
</table>

### Security &amp; privacy

<table>
  <tr>
    <td width="26%" valign="top"><strong>Electron hardening</strong></td>
    <td>All seven Electron apps run with <code>contextIsolation</code> enabled and <code>nodeIntegration</code> disabled; six also enable the renderer sandbox, and native capability is exposed through a preload bridge where needed.</td>
  </tr>
  <tr>
    <td valign="top"><strong>Localhost-only engine</strong></td>
    <td>AnyGrab Pro's download engine binds to <code>127.0.0.1</code> with a random per-launch auth token; settings, history and downloads stay on the machine, and browser cookies are read locally only when the user opts in.</td>
  </tr>
  <tr>
    <td valign="top"><strong>Crash-safe saves</strong></td>
    <td>Block Clicker writes atomic JSON saves with <code>.bak</code> rotation, quarantines corrupt files and warns if storage is unavailable; Get Away (Bhabhi) persists stats and preferences under <code>%APPDATA%</code>.</td>
  </tr>
  <tr>
    <td valign="top"><strong>Verifiable artifacts</strong></td>
    <td>Aether Launcher verifies downloads across its parallel pipeline; Neo Tokyo 2099 publishes a SHA-256 checksum alongside its installer; every release is attached to a public, versioned GitHub Release.</td>
  </tr>
</table>

### Stack

| Layer | Technology |
| --- | --- |
| Languages | TypeScript, JavaScript, Python, HTML, CSS |
| Interface | React 19, Tailwind CSS 4, Framer Motion, Lucide |
| Build & tooling | Vite 7, electron-builder, Inno Setup 6 |
| Desktop shell | Electron (7 apps) · Python + pywebview (Aether Launcher) |
| Graphics & audio | Three.js, Canvas 2D, Web Audio API, CSS |
| Mathematics & data | mathjs BigNumber, native BigInt, local storage |
| Delivery | GitHub Actions, GitHub Releases, MIT License |
---

## Open source

Every repository is MIT-licensed and documented. Five products ship the full community-health set (<code>CHANGELOG</code>, <code>SECURITY</code>, <code>CONTRIBUTING</code>, <code>SUPPORT</code>, <code>CODE_OF_CONDUCT</code>), Get Away (Bhabhi) adds <code>CHANGELOG</code>, <code>SECURITY</code> and <code>CONTRIBUTING</code>, and six repositories run automated GitHub Actions checks.

<table>
  <tr>
    <th align="left">Repository</th>
    <th align="left">Documentation</th>
    <th align="left">Automated checks</th>
  </tr>
  <tr>
    <td><a href="https://github.com/rushbytelabs/block-clicker"><strong>Block Clicker</strong></a></td>
    <td><sub>CHANGELOG · SECURITY · CONTRIBUTING · SUPPORT · CODE_OF_CONDUCT</sub></td>
    <td><a href="https://github.com/rushbytelabs/block-clicker/actions/workflows/build.yml"><img src="https://github.com/rushbytelabs/block-clicker/actions/workflows/build.yml/badge.svg" alt="Build — passing" /></a><br /><sub>typecheck · build · Windows installer</sub></td>
  </tr>
  <tr>
    <td><a href="https://github.com/rushbytelabs/aether-launcher"><strong>Aether Launcher</strong></a></td>
    <td><sub>CHANGELOG · SECURITY · CONTRIBUTING · SUPPORT · CODE_OF_CONDUCT</sub></td>
    <td><sub>—</sub></td>
  </tr>
  <tr>
    <td><a href="https://github.com/rushbytelabs/coast-rush"><strong>Coast Rush</strong></a></td>
    <td><sub>LICENSE · README</sub></td>
    <td><a href="https://github.com/rushbytelabs/coast-rush/actions/workflows/ci.yml"><img src="https://github.com/rushbytelabs/coast-rush/actions/workflows/ci.yml/badge.svg" alt="CI — passing" /></a><br /><sub>race tests · production build</sub></td>
  </tr>
  <tr>
    <td><a href="https://github.com/rushbytelabs/neo-tokyo-2099"><strong>Neo Tokyo 2099</strong></a></td>
    <td><sub>CHANGELOG · SECURITY · CONTRIBUTING · SUPPORT · CODE_OF_CONDUCT</sub></td>
    <td><a href="https://github.com/rushbytelabs/neo-tokyo-2099/actions/workflows/checks.yml"><img src="https://github.com/rushbytelabs/neo-tokyo-2099/actions/workflows/checks.yml/badge.svg" alt="Checks — passing" /></a><br /><sub>typecheck · systems tests · web build</sub></td>
  </tr>
  <tr>
    <td><a href="https://github.com/rushbytelabs/anygrab-pro"><strong>AnyGrab Pro</strong></a></td>
    <td><sub>LICENSE · README</sub></td>
    <td><sub>—</sub></td>
  </tr>
  <tr>
    <td><a href="https://github.com/rushbytelabs/advanced-tauri-react-calculator"><strong>SuperCalc Ultra</strong></a></td>
    <td><sub>CHANGELOG · SECURITY · CONTRIBUTING · SUPPORT · CODE_OF_CONDUCT</sub></td>
    <td><a href="https://github.com/rushbytelabs/advanced-tauri-react-calculator/actions/workflows/ci.yml"><img src="https://github.com/rushbytelabs/advanced-tauri-react-calculator/actions/workflows/ci.yml/badge.svg" alt="CI — passing" /></a><br /><sub>typecheck · production build</sub></td>
  </tr>
  <tr>
    <td><a href="https://github.com/rushbytelabs/ridge-rush"><strong>Ridge Rush</strong></a></td>
    <td><sub>CHANGELOG · SECURITY · CONTRIBUTING · SUPPORT · CODE_OF_CONDUCT</sub></td>
    <td><a href="https://github.com/rushbytelabs/ridge-rush/actions/workflows/build.yml"><img src="https://github.com/rushbytelabs/ridge-rush/actions/workflows/build.yml/badge.svg" alt="Build — passing" /></a><br /><sub>typecheck · build · portable package</sub></td>
  </tr>
  <tr>
    <td><a href="https://github.com/rushbytelabs/get-away-bhabhi"><strong>Get Away (Bhabhi)</strong></a></td>
    <td><sub>CHANGELOG · SECURITY · CONTRIBUTING</sub></td>
    <td><a href="https://github.com/rushbytelabs/get-away-bhabhi/actions/workflows/ci.yml"><img src="https://github.com/rushbytelabs/get-away-bhabhi/actions/workflows/ci.yml/badge.svg" alt="CI — passing" /></a><br /><sub>typecheck · format check · build</sub></td>
  </tr>
</table>

---

## Releases

### How we ship

1. **Design & build** — each product is a real, self-contained codebase with its own README covering features, screenshots, tech stack, download and build-from-source steps.
2. **Package for Windows** — seven products ship through branded Inno Setup 6 installers with Start-menu entries and uninstallers; Ridge Rush ships as a single-file portable executable built with electron-builder.
3. **Publish a versioned release** — every product has a tagged GitHub Release with its Windows build attached, published between 18 and 22 December 2026. Neo Tokyo 2099 also publishes a SHA-256 checksum alongside its installer.
4. **Keep it inspectable** — source, licence, documentation and release notes live in each repository, and the workflow badges above link to live CI runs.

### Release history

| Product | Version | Published | Windows build | Size |
| --- | --- | --- | --- | --- |
| [Block Clicker](https://github.com/rushbytelabs/block-clicker/releases/latest) | v1.0.0 | 2026-12-22 | Inno Setup installer | 78.0 MB |
| [Aether Launcher](https://github.com/rushbytelabs/aether-launcher/releases/latest) | v1.0.0 | 2026-12-21 | Inno Setup installer | 53.5 MB |
| [Neo Tokyo 2099](https://github.com/rushbytelabs/neo-tokyo-2099/releases/latest) | v1.0.0 | 2026-12-21 | Inno Setup installer + SHA-256 | 112.2 MB |
| [SuperCalc Ultra](https://github.com/rushbytelabs/advanced-tauri-react-calculator/releases/latest) | v1.0.0 | 2026-12-20 | Inno Setup installer | 107.2 MB |
| [Ridge Rush](https://github.com/rushbytelabs/ridge-rush/releases/latest) | v1.0.0 | 2026-12-20 | Portable executable | 90.1 MB |
| [Get Away (Bhabhi)](https://github.com/rushbytelabs/get-away-bhabhi/releases/latest) | v1.0.0 | 2026-12-19 | Inno Setup installer | 106.9 MB |
| [Coast Rush](https://github.com/rushbytelabs/coast-rush/releases/latest) | v1.0.0 | 2026-12-19 | Inno Setup installer | 111.9 MB |
| [AnyGrab Pro](https://github.com/rushbytelabs/anygrab-pro/releases/latest) | v1.0.0 | 2026-12-18 | Inno Setup installer | 172.0 MB |

<p>
  <sub>8 Windows builds · 9 Release assets · live download totals on the studio snapshot card below · 100% MIT-licensed source.</sub>
</p>

---

## Studio snapshot

<a href="https://github.com/rushbytelabs?tab=repositories">
  <img src="assets/studio-card.svg" alt="RushByte Labs studio snapshot — products shipped, public releases, Windows builds and language share" width="100%" />
</a>

<p>
  <sub>Totals are pulled from the public GitHub API by <code>assets/update-card.py</code> and refreshed daily through GitHub Actions.</sub>
</p>

---

## Contact

<p>
  <a href="https://www.youtube.com/@RushByteLabs"><img alt="YouTube — @RushByteLabs" src="https://img.shields.io/badge/YouTube-@RushByteLabs-FF0033?style=flat-square&logo=youtube&logoColor=white" /></a>
  <a href="https://github.com/rushbytelabs"><img alt="GitHub — rushbytelabs" src="https://img.shields.io/badge/GitHub-rushbytelabs-181717?style=flat-square&logo=github&logoColor=white" /></a>
</p>

<p>
  <sub>Collaboration, freelance builds and bug reports: open an issue on the relevant repository. All products are MIT-licensed — fork, study or contribute.</sub>
</p>
</table>
