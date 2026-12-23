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
    <a href="#about">About</a> &nbsp;·&nbsp;
    <a href="#featured-products">Products</a> &nbsp;·&nbsp;
    <a href="#engineering">Engineering</a> &nbsp;·&nbsp;
    <a href="#how-we-ship">How we ship</a> &nbsp;·&nbsp;
    <a href="#stack">Stack</a> &nbsp;·&nbsp;
    <a href="#release-history">Releases</a> &nbsp;·&nbsp;
    <a href="#studio-snapshot">Snapshot</a> &nbsp;·&nbsp;
    <a href="#contact">Contact</a>
  </p>
</div>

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
| **Toolbox** | TypeScript, React 19, Tailwind CSS 4, Vite, Electron, Three.js, Canvas 2D, Python, pywebview, Inno Setup |

---

## Featured products

<table>
  <tr>
    <td width="33.33%" valign="top">
      <a href="https://github.com/rushbytelabs/block-clicker">
        <img src="assets/projects/block-clicker.png" alt="Block Clicker — Mining Deck dashboard" width="100%" />
      </a>
      <br /><br />
      <a href="https://github.com/rushbytelabs/block-clicker"><strong>Block Clicker</strong></a> · <sub>v1.0.0</sub><br />
      <sub>Idle block-mining simulator for Windows and the web. Tap the block, build an upgrade shop and automate the whole operation.</sub>
      <ul>
        <li>14 worlds, 40 pets across 6 rarities, 10 upgrades with <code>x1 / x10 / x100 / MAX</code> bulk buying</li>
        <li>Rebirths, StarDust, boosts and an Ascension meta-layer, plus offline earnings and crash-safe local saves</li>
        <li>Neon dark and "Daybreak" light themes; in-game store runs in free demo mode with no real payments</li>
      </ul>
      <sub><strong>React 19 · TypeScript · Tailwind CSS 4 · Electron · Inno Setup</strong></sub><br /><br />
      <sub><a href="https://github.com/rushbytelabs/block-clicker/releases/latest"><strong>Download for Windows · 78.0 MB</strong></a></sub>
    </td>
    <td width="33.33%" valign="top">
      <a href="https://github.com/rushbytelabs/aether-launcher">
        <img src="assets/projects/aether-launcher.png" alt="Aether Launcher — Home dashboard" width="100%" />
      </a>
      <br /><br />
      <a href="https://github.com/rushbytelabs/aether-launcher"><strong>Aether Launcher</strong></a> · <sub>v1.0.0</sub><br />
      <sub>A glassmorphism Minecraft launcher with offline accounts, Fabric support, Modrinth browsing and per-version Java.</sub>
      <ul>
        <li>One-click Fabric installs, live Mojang version manifest (Releases, Snapshots, Classic), parallel SHA-1 verified downloads</li>
        <li>Bundled Eclipse Temurin JRE 25 plus automatic Adoptium downloads and detection of installed JDKs</li>
        <li>Built-in Modrinth browser (mods, shaders, resource packs, modpacks), world manager with ZIP backups, system optimizer, Dark Aurora / AMOLED / Daylight themes</li>
      </ul>
      <sub><strong>Python · pywebview · JavaScript · Inno Setup</strong></sub><br /><br />
      <sub><a href="https://github.com/rushbytelabs/aether-launcher/releases/latest"><strong>Download for Windows · 53.5 MB</strong></a></sub>
    </td>
    <td width="33.33%" valign="top">
      <a href="https://github.com/rushbytelabs/coast-rush">
        <img src="assets/projects/coast-rush.png" alt="Coast Rush — Pacific Highway menu" width="100%" />
      </a>
      <br /><br />
      <a href="https://github.com/rushbytelabs/coast-rush"><strong>Coast Rush</strong></a> · <sub>v1.0.0</sub><br />
      <sub>Arcade sprint along a 2.4 km Pacific coastline. Weave through traffic, collect energy cells and burn N₂O through three modes.</sub>
      <ul>
        <li>Solo time trial, split-screen Duel with chase cameras, and an overhead Classic mode</li>
        <li>Hand-built driving model at a fixed 120 Hz step; procedural cliffs, palms, waterfront towers and an animated sea shader</li>
        <li>Three.js rendering with bloom post-processing, speed-sensitive FOV, and fully synthesised Web Audio sound</li>
      </ul>
      <sub><strong>TypeScript · Three.js · Web Audio · Electron · Inno Setup</strong></sub><br /><br />
      <sub><a href="https://github.com/rushbytelabs/coast-rush/releases/latest"><strong>Download for Windows · 111.9 MB</strong></a></sub>
    </td>
  </tr>
</table>

### More products

<table>
  <tr>
    <td width="220" valign="top"><a href="https://github.com/rushbytelabs/neo-tokyo-2099"><img src="assets/projects/neo-tokyo-2099.jpg" alt="Neo Tokyo 2099 — title screen" width="220" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/neo-tokyo-2099"><strong>Neo Tokyo 2099</strong></a> · <sub>v1.0.0</sub><br />
      <sub>Explore a neon cyberpunk city in 3D. Six districts — Downtown, Commercial, Industrial, Underground Metro, Rooftops and the Central Megatower — with animated traffic, neon signage and wet-street reflections. Dynamic weather and time, in-world transit terminals and a city map, four graphics presets, plus keyboard/mouse and touch controls. Desktop app and standalone browser build both run offline.</sub><br /><br />
      <sub><strong>Three.js · React 19 · TypeScript · Electron</strong></sub>
    </td>
    <td width="150" valign="top"><sub><a href="https://github.com/rushbytelabs/neo-tokyo-2099/releases/latest"><strong>Download v1.0.0</strong></a><br />112.2 MB installer<br />+ SHA-256 checksum</sub></td>
  </tr>
  <tr>
    <td valign="top"><a href="https://github.com/rushbytelabs/anygrab-pro"><img src="assets/projects/anygrab-pro.png" alt="AnyGrab Pro — Discover screen" width="220" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/anygrab-pro"><strong>AnyGrab Pro</strong></a> · <sub>v1.0.0</sub><br />
      <sub>Local-first universal video downloader for Windows. Powered by yt-dlp and FFmpeg with a wide list of named supported sites plus generic page discovery for anything else. Choose quality and container (MP4, WebM, MKV) or audio-only (MP3, M4A); up to 32 parallel fragments and 6 concurrent downloads; browser-cookie import, clipboard detection, post-processing (subtitles, chapters, metadata, cover art) and download history. The engine binds to 127.0.0.1 with a per-launch token and stores everything on your machine.</sub><br /><br />
      <sub><strong>React 19 · TypeScript · Tailwind CSS 4 · Electron · yt-dlp · FFmpeg</strong></sub>
    </td>
    <td valign="top"><sub><a href="https://github.com/rushbytelabs/anygrab-pro/releases/latest"><strong>Download v1.0.0</strong></a><br />172.0 MB installer</sub></td>
  </tr>
  <tr>
    <td valign="top"><a href="https://github.com/rushbytelabs/advanced-tauri-react-calculator"><img src="assets/projects/supercalc-ultra.png" alt="SuperCalc Ultra — Scientific mode" width="220" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/advanced-tauri-react-calculator"><strong>SuperCalc Ultra</strong></a> · <sub>v1.0.0</sub><br />
      <sub>An engineering-grade calculator with 64-digit precision and five calculation modes. Scientific &amp; standard with <code>mathjs</code> BigNumber (trig, hyperbolic, logs, DEG/RAD/GRAD, memory register), programmer mode with exact native <code>BigInt</code> (64-bit, HEX/DEC/OCT/BIN readout, bitwise ops, 8/16/32/64-bit words), unit converter spanning 11 categories (length, mass, temperature, area, volume, speed, time, data, pressure, energy, angle), multi-function graphing with pan and zoom, and a 4×4 matrix solver. One shared history persists across modes and can be recalled into the current expression.</sub><br /><br />
      <sub><strong>React 19 · TypeScript · Tailwind CSS 4 · mathjs · Electron · Inno Setup</strong></sub>
    </td>
    <td valign="top"><sub><a href="https://github.com/rushbytelabs/advanced-tauri-react-calculator/releases/latest"><strong>Download v1.0.0</strong></a><br />107.2 MB installer</sub></td>
  </tr>
  <tr>
    <td valign="top"><a href="https://github.com/rushbytelabs/ridge-rush"><img src="assets/projects/ridge-rush.png" alt="Ridge Rush — gameplay" width="220" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/ridge-rush"><strong>Ridge Rush</strong></a> · <sub>v1.0.0</sub><br />
      <sub>A physics-driven hill-climb racer rendered on Canvas 2D. Hand-tuned arcade physics (wheelspin, gravity, air rotation, slope grip), a procedural mountain with grass, rock and dust layers, fuel economy where coasting conserves fuel, coin pickups, and personal bests saved locally. Responsive HUD with speedometer dial and fuel bar; keyboard (WASD/arrows) and touch pedal controls; fully procedural Web Audio sound; hardened Electron shell; custom SVG brand identity and PWA manifest.</sub><br /><br />
      <sub><strong>React 19 · TypeScript · Canvas 2D · Web Audio · Electron</strong></sub>
    </td>
    <td valign="top"><sub><a href="https://github.com/rushbytelabs/ridge-rush/releases/latest"><strong>Download v1.0.0</strong></a><br />90.1 MB portable exe</sub></td>
  </tr>
  <tr>
    <td valign="top"><a href="https://github.com/rushbytelabs/get-away-bhabhi"><img src="assets/projects/get-away-bhabhi.jpg" alt="Get Away (Bhabhi) — your turn at the table" width="220" /></a></td>
    <td valign="top">
      <a href="https://github.com/rushbytelabs/get-away-bhabhi"><strong>Get Away (Bhabhi)</strong></a> · <sub>v1.0.0</sub><br />
      <sub>The classic Indian shedding card game for 3–8 players. Faithful rules — led suit, Thoku, the opening Thoku Maaf turn, winner-takes-the-pile and the two-player high-card endgame. Bots count cards and track voids, lead position-aware and duck safely; adaptive table layouts with emoji reactions; fully synthesised Web Audio mix; stats and preferences persisted to <code>%APPDATA%\get-away-bhabhi</code>; hint button, keyboard and mouse play.</sub><br /><br />
      <sub><strong>React 19 · TypeScript · Tailwind CSS 4 · Web Audio · Electron · Inno Setup</strong></sub>
    </td>
    <td valign="top"><sub><a href="https://github.com/rushbytelabs/get-away-bhabhi/releases/latest"><strong>Download v1.0.0</strong></a><br />106.9 MB installer</sub></td>
  </tr>
</table>

---

## Engineering

<table>
  <tr>
    <td width="24%" valign="top"><strong>Desktop security by default</strong></td>
    <td>All seven Electron apps run with <code>contextIsolation</code> enabled and <code>nodeIntegration</code> disabled — six also keep the renderer sandboxed, and native capability is exposed through preload bridges where needed.</td>
  </tr>
  <tr>
    <td valign="top"><strong>Local-first data</strong></td>
    <td>Game saves, settings, histories and libraries live on the user's machine — <code>localStorage</code>, <code>%APPDATA%</code> or an offline profile — rather than behind a hosted backend. AnyGrab Pro's engine binds to <code>127.0.0.1</code> with a per-launch token.</td>
  </tr>
  <tr>
    <td valign="top"><strong>Precision where it counts</strong></td>
    <td>SuperCalc Ultra computes at 64-digit precision with <code>mathjs</code> BigNumber and exact 64-bit integer maths with native <code>BigInt</code>; Aether Launcher's multi-threaded download pipeline verifies every file with SHA-1.</td>
  </tr>
  <tr>
    <td valign="top"><strong>Real engines, not wrappers</strong></td>
    <td>Coast Rush and Neo Tokyo 2099 render with Three.js; Ridge Rush draws on a native Canvas 2D renderer; Get Away (Bhabhi) and Coast Rush synthesise their audio through the Web Audio API.</td>
  </tr>
  <tr>
    <td valign="top"><strong>Open source throughout</strong></td>
    <td>All eight products are MIT-licensed with public source, issues and release history on GitHub.</td>
  </tr>
</table>

---

## How we ship

1. **Design & build** — each product is a real, self-contained codebase with its own README covering features, screenshots, tech stack, download and build-from-source steps.
2. **Package for Windows** — seven products ship through branded Inno Setup 6 installers with Start-menu entries and uninstallers; Ridge Rush ships as a single-file portable executable built with electron-builder.
3. **Publish a versioned release** — every product has a tagged GitHub Release with its Windows build attached, published between 18 and 22 December 2026. Neo Tokyo 2099 also publishes a SHA-256 checksum alongside its installer.
4. **Keep it inspectable** — source, licence, documentation and release notes live in each repository, and six repositories run GitHub Actions workflows (typechecks, tests and production builds) on push and pull request.

---

## Stack

| Layer | Technology |
| --- | --- |
| Languages | TypeScript, JavaScript, Python, HTML, CSS |
| Interface | React 19, Tailwind CSS 4, Framer Motion, Lucide |
| Build & tooling | Vite 7, electron-builder, Inno Setup 6 |
| Desktop shell | Electron (7 apps) · Python + pywebview (Aether Launcher) |
| Graphics & audio | Three.js, Canvas 2D, Web Audio API, CSS |
| Mathematics & data | mathjs BigNumber, native BigInt, local storage |
| Distribution | GitHub Actions, GitHub Releases, MIT License |

---

## Release history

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
