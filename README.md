<p align="center">
  <img src="docs/banner.png" alt="Project Eternus, the build lab for Deadlock" width="100%">
</p>

<p align="center">
  <a href="https://github.com/RealLewski/Project-Eternus/releases/latest"><img src="https://img.shields.io/github/v/release/RealLewski/Project-Eternus?label=latest&color=96e0dc&labelColor=0b0d11" alt="Latest version"></a>
  <a href="https://github.com/RealLewski/Project-Eternus/releases"><img src="https://img.shields.io/github/downloads/RealLewski/Project-Eternus/total?label=downloads&color=96e0dc&labelColor=0b0d11" alt="Downloads"></a>
  <img src="https://img.shields.io/badge/Windows-10%20%7C%2011-96e0dc?labelColor=0b0d11" alt="Windows 10 and 11">
  <img src="https://img.shields.io/badge/price-free-96e0dc?labelColor=0b0d11" alt="Free">
</p>

<h3 align="center">
  <a href="https://github.com/RealLewski/Project-Eternus/releases/latest">Download the latest version</a>
</h3>

Project Eternus is a free desktop app for [Deadlock](https://store.steampowered.com/app/1422450/Deadlock/). It works out an item build for every hero from how the hero's abilities and items actually interact, checks each build against real matches at your rank, and rebuilds everything every night. It also tracks your live match, shows who counters you, and reviews your games afterwards.

It is a fan project and is not affiliated with or endorsed by Valve.

## What it does

### A build for every hero, at your rank

<img src="docs/shot-build.png" alt="The build page for a hero" width="100%">

- **Gun, spirit and hybrid builds for all 44 heroes,** with the ideal style marked for each one.
- **Laid out like the in-game editor:** Priority, Core, Delay and Optional boxes per tier, a sell order, and the final twelve slots.
- **Built from mechanics first.** Each build starts from how the kit and the items trigger each other. Match data is used to check the result, not to choose it.
- **Matched to your rank.** Builds are tested on matches from your own rank band, with a separate set for high-rank play.
- **Rebuilt every night,** and again when a patch lands.
- **Public builds too:** the most-played community builds for each hero at your rank, updated nightly.

### Pick the right hero

<img src="docs/shot-heroes.png" alt="The hero page with best picks" width="100%">

- **Your best picks,** ranked from your own match history.
- **Your win rate on every hero,** next to how that hero does at your rank.
- **Quick search** with Ctrl+K to jump to any hero or page.

### Know who counters you

<img src="docs/shot-counters.png" alt="The counters page with an enemy team picked" width="100%">

- **Pick the enemy team** and the build re-tests itself against those six heroes.
- **Counter items,** with how much each one helps against that team.
- **Live match tracking:** the app finds your match during the countdown, lists the heroes in it, and shows both teams, their ranks and the heroes that counter yours about a minute later.

### Review your own play

<img src="docs/shot-account.png" alt="The account page with rank, stats and coaching" width="100%">

- **Your rank and an estimated rank** from the lobbies you are placed in.
- **Match reviews:** what you bought compared with what the build called for.
- **Coaching:** your numbers against players at your rank who win on the same heroes.

### An overlay and a look you choose

<img src="docs/shot-settings.png" alt="The settings page" width="100%">

- **An in-game overlay** with timers for the things that matter, placed where you want them. The timers follow the match clock on your screen, so they stop when the game is paused.
- **Counter hints,** if you want them: one line that names the enemy who is ahead and the item from your build that answers them.
- **Themes, accent colours, backdrops and sound sets.**
- **A hotkey** to show and hide the window over the game. The app otherwise sits in the system tray.

## Install

1. **[Download the installer](https://github.com/RealLewski/Project-Eternus/releases/latest)** (25 MB, Windows 10 or 11, 64-bit) and run it.
2. Windows will say the publisher is unknown, because the installer is not signed. Choose **More info**, then **Run anyway**.
3. In Steam, right-click Deadlock, open **Properties**, and add `-condebug` to **Launch Options**. This lets the app see which match you are in.
4. Open Project Eternus. A short guide walks you through linking your Steam profile.
5. High-rank builds for every hero are there right away, and your last games load within a few minutes. In the background the app downloads match data to work out its own builds at your rank. That takes an hour or more, needs several gigabytes of disk space, and only starts while Deadlock is closed.

## Updating

The app tells you when a newer version is out. Press **Update now** and it downloads the new version, checks it, installs it and reopens. Your settings and data are kept.

Every version and its changes are listed under [Releases](https://github.com/RealLewski/Project-Eternus/releases).

## Privacy and safety

- **What it reads:** Deadlock's `console.log`, to detect your matches, and public match data and the public spectator broadcast through [deadlock-api.com](https://deadlock-api.com).
- **What it looks at on screen:** during a match, with Deadlock in front, the overlay copies the small area behind its own panels for the glass effect, and a thin strip around the match clock so its timers stop when the game is paused. Those pictures are not saved or sent. The clock reading can be turned off in the overlay's Timers settings.
- **What it never does:** it does not read or change game memory or game files.
- **Where it runs:** on your own PC. Your settings and data stay there.
- **The overlay** is a separate, click-through window drawn over the game. How Valve treats any third-party overlay is Valve's decision, so use it at your own judgment.

## Found a problem?

Use **Report a problem** in Settings, under Health. It collects what is needed, shows it to you first, and opens it as an issue here. You can also [open an issue](https://github.com/RealLewski/Project-Eternus/issues) yourself.

## Questions

**Is it free?**
Yes. There is nothing to pay for and no account to create.

**Does it work on Mac or Linux?**
Not yet. It is Windows only for now.

**Why does Windows warn me about the installer?**
The installer is not code-signed, so Windows does not recognise the publisher. Each release lists the installer's SHA-256 checksum so you can confirm the file is the one published here.

**Where does the match data come from?**
From the community service [deadlock-api.com](https://deadlock-api.com).

**I found a bug or have an idea.**
Open an [issue](https://github.com/RealLewski/Project-Eternus/issues). Feedback is welcome.

## Licence and credits

Project Eternus is free for personal, non-commercial use. See [LICENSE](LICENSE) for the terms and [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt) for the software it is built with.

Deadlock, its heroes, items and artwork are the property of Valve Corporation. Project Eternus is a fan-made tool and is not affiliated with or endorsed by Valve.
