# Document sources

The 16 files in `docs/` come from the **PostHog Handbook**, the public employee and company handbook of PostHog Inc.

- Source repository: https://github.com/PostHog/posthog.com (folder `contents/handbook/`)
- License: the repo's `LICENSE` file says the `/contents/` folder is under the **MIT License**. The copyright notice and permission notice are in `THIRD_PARTY_LICENSE.txt`.
- Retrieved: December 2026.

## What was changed
- Each file was copied from `contents/handbook/` and renamed, with the folder name as a prefix, for example `people/time-off.md` became `people_time-off.md`.
- The YAML header was replaced by a plain `# Title` line.
- `import` lines and website components such as `<SmallTeam>` were removed. Their inner text was kept.
- Plain HTML tags such as `<details>` and `<li>` were removed. The text was kept.
- No sentences were reworded.
