<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/hero-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/hero-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <img src="./assets/hero-light.svg" alt="Gökhan Tekyıldırım — software developer and medical intern. Where medicine meets code." width="1200">
</picture>

<p align="center">
  <a href="https://geekhan.com"><b>geekhan.com ↗</b></a> &nbsp; · &nbsp;
  <a href="https://github.com/GokhanOfficial?tab=repositories"><b>Explore my code ↗</b></a> &nbsp; · &nbsp;
  <a href="./README.tr.md">Türkçe</a>
</p>

### Builder by habit, clinician in training.

I'm **Gökhan**, a software developer since **2018** and a 6th-year medical student at **Sivas Cumhuriyet University**, Türkiye. I build the things I want to use: AI tools, backends and small services I run on my own servers.

My focus is **LLMs and practical AI**, especially where they meet healthcare, and **efficient, self-hosted software**: single binaries, low memory, easy to back up and recover. Rust and Go for the core, TypeScript for the interface.

**Interested in:** AI tooling · health tech · self-hosting · open source.

## Selected work

Four projects, each solving a different engineering problem.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/GokhanOfficial/Distilla"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-distilla-dark.svg"><img src="./assets/project-distilla-light.svg" alt="Distilla: documents, audio and video distilled into Markdown" width="580"></picture></a>
<h3>01 / Distilla</h3>
<p><b>Documents, audio and video, distilled into Markdown.</b></p>
<p>An AI workspace that turns PDFs, Office files, images, audio and video into clean, editable Markdown, summarises them with live streaming, and exports print-ready A4 PDFs with math. One compiled Rust binary with an embedded Svelte 5 interface.</p>
<p><code>Rust</code> <code>Axum</code> <code>Svelte 5</code> <code>LLM</code></p>
<p><a href="https://github.com/GokhanOfficial/Distilla"><b>Explore the code ↗</b></a> · <a href="https://distilla.geekhan.com"><b>Try it online ↗</b></a><br><sub>Hosted instance at distilla.geekhan.com.</sub></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/GokhanOfficial/Gokupper"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-gokupper-dark.svg"><img src="./assets/project-gokupper-light.svg" alt="Gokupper: Docker host backups, checksummed and encrypted" width="580"></picture></a>
<h3>02 / Gokupper</h3>
<p><b>A backup you cannot restore is not a backup.</b></p>
<p>Automated backup and disaster recovery for a Docker host. It finds containers, volumes and databases, streams them checksummed and encrypted to an rclone remote, and can rebuild the host from there. One static binary, no third-party Go modules.</p>
<p><code>Go</code> <code>rclone</code> <code>Docker</code> <code>PostgreSQL</code></p>
<p><a href="https://github.com/GokhanOfficial/Gokupper"><b>Explore the code ↗</b></a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/GokhanOfficial/CaloriX"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-calorix-dark.svg"><img src="./assets/project-calorix-light.svg" alt="CaloriX: a meal photo turned into calories and macros by AI" width="580"></picture></a>
<h3>03 / CaloriX</h3>
<p><b>Snap a meal, get the macros.</b></p>
<p>A calorie and nutrition tracker with AI food recognition from a photo or a sentence, plus an AI chat assistant that knows your logs and goals. A Flutter app for Android and web with home-screen widgets and 12 languages, on a Supabase backend.</p>
<p><code>Flutter</code> <code>Dart</code> <code>Supabase</code> <code>LLM</code></p>
<p><a href="https://github.com/GokhanOfficial/CaloriX"><b>Explore the code ↗</b></a><br><sub>Docs are in Turkish, with an <a href="https://github.com/GokhanOfficial/CaloriX/blob/main/README_EN.md">English README</a>.</sub></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/GokhanOfficial/GeekGameLibrary"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/project-geekgamelibrary-dark.svg"><img src="./assets/project-geekgamelibrary-light.svg" alt="GeekGameLibrary: four game stores merged into one pooled library" width="580"></picture></a>
<h3>04 / GeekGameLibrary</h3>
<p><b>Who owns what, across every store.</b></p>
<p>A self-hosted, invite-only app that merges Steam, Epic, GOG and Amazon libraries and lets friends browse one pooled library. Store tokens are encrypted at rest. One Go binary with an embedded React app and SQLite.</p>
<p><code>Go</code> <code>React</code> <code>TypeScript</code> <code>SQLite</code></p>
<p><a href="https://github.com/GokhanOfficial/GeekGameLibrary"><b>Explore the code ↗</b></a></p>
</td>
</tr>
</table>

<details>
<summary><b>Also building</b></summary>

- **[GeekDomainBot](https://github.com/GokhanOfficial/GeekDomainBot)**: a Telegram bot that tracks domain and SSL certificate expiry. Rust, no async runtime, runs in 64 MB.
- **[BeyinMaketi](https://github.com/GokhanOfficial/BeyinMaketi)**: turns the FreeSurfer brain surface into a printable A4 papercraft model with an illustrated assembly guide. Python.
- **[SivasYemek](https://github.com/GokhanOfficial/SivasYemek)**: the daily menus of three dining halls in Sivas (dorms, university, hospital) on one page. Python standard library only.
- **[geek-base](https://github.com/GokhanOfficial/geek-base)**: a shared multi-arch Alpine runtime image (Python, ffmpeg, rclone) that my media services build on.
- **[DropFile](https://github.com/GokhanOfficial/DropFile)**: temporary file sharing with server-side AES-256-GCM encryption.

</details>

## What I work with

| Area | Technologies I use |
| :--- | :--- |
| **Languages** | Rust, Go, TypeScript, Python, C# |
| **Interfaces** | Svelte 5, React, Tailwind CSS, Flutter |
| **Backends & data** | Axum / Tokio, Go `net/http`, Node.js, SQLite, PostgreSQL, Supabase |
| **AI** | LLM pipelines, OpenAI-compatible APIs, LiteLLM, speech-to-text and summarisation |
| **Infrastructure** | Docker, GitHub Actions, rclone, Linux self-hosting |

I like software that does one job, stays light, and fails loudly instead of silently.

## GitHub, in context

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/generated/github-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/generated/github-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/github-dark.svg">
  <img src="./assets/generated/github-light.svg" alt="GitHub contributions over the last 26 weeks, and language shares across owned public repositories." width="1200">
</picture>

<sub>Regenerated weekly by GitHub Actions from public GitHub data. Contributions follow the public contribution calendar. Language shares are code bytes across owned public repositories, excluding forks, mirrors and markup or build files. They show where the code is, not skill or time spent; most of the Dart and much of the TypeScript come from CaloriX.</sub>

<details>
<summary>Data sources and scope</summary>

Contributions come from the [GitHub GraphQL contribution calendar](https://docs.github.com/en/graphql/reference/objects#contributioncalendar). Languages come from the [repository languages API](https://docs.github.com/en/rest/repos/repos#list-repository-languages). Private repositories are not counted.

[View the data](./assets/generated/github-data.json) · [Chart script](./scripts/update_charts.py) · [Update workflow](./.github/workflows/profile-charts.yml)

</details>

## Let's talk.

For open-source work, AI tooling or health-tech projects, reach me through **[geekhan.com](https://geekhan.com)**.

<p align="right"><sub>Gökhan Tekyıldırım / <a href="https://github.com/GokhanOfficial">@GokhanOfficial</a></sub></p>
