<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/scene-night.svg">
  <img alt="Pixel-art scene: Hicham Boulahboub, software engineer. On the left the family's flat, cut open in an apartment building: the kids play in the living room while he repairs a toy car, the washing machine, the dishwasher and a phone, and in between cycles to the Claranet office to work at his MacBook and, back home, does a few pull-ups in the hallway doorway. In the hallway an old Kindle shows the week and a Raspberry Pi blinks on top of a 3D printer that still waits in its box. Next to the office a factory built as a CI/CD pipeline: GitLab, Docker, tests, Helm, Argo CD and Kubernetes, watched by Grafana, turning commits into packages that customers pick up." src="assets/scene-day.svg" width="100%">
</picture>

<p align="center">
  Software engineer at <b>Claranet Germany</b>. I build software, and more and more of it is agentic:
  AI agents that plan, write, test and review code next to engineers. I'm also deep in the platform
  it runs on, from the pipeline to the cluster.
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-work-night.svg">
  <img alt="At work" src="assets/h-work-day.svg" width="100%">
</picture>

At Claranet more and more of my work is agentic: AI agents take a change from the plan to the
code, the tests and the review, and a person approves every merge. I build those workflows and
the tooling around them.

I write software for our own products and for customers, close to the platform it runs on:
Kubernetes, GitOps and CI/CD. The route is always the same, from a merge request to something
running in production, reviewed, versioned and documented.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-pipeline-night.svg">
  <img alt="The pipeline" src="assets/h-pipeline-day.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-night.svg">
  <img alt="Pipeline stations: code in GitLab, build with Docker, test, package with Helm, sync with Argo CD, run on Kubernetes" src="assets/pipeline-day.svg" width="100%">
</picture>

This is the route every change takes, in the banner's factory and in real life. GitLab CI runs
the stages from build to pack, Argo CD takes over from there:

| | Stage | Tool | What happens |
|:-:|:--|:--|:--|
| <img src="assets/logo-gitlab.svg" width="28" alt=""> | Code | GitLab | Merge requests with review. Nothing reaches `main` without a second pair of eyes. |
| <img src="assets/logo-docker.svg" width="28" alt=""> | Build | Docker | Every change becomes a versioned container image. |
| <img src="assets/logo-test.svg" width="28" alt=""> | Test | Test suites, gitleaks | Unit and integration tests, and secret scanning before anything leaves a laptop. |
| <img src="assets/logo-helm.svg" width="28" alt=""> | Pack | Helm, helmfile | Images become Helm charts with semantic versions and changelogs. |
| <img src="assets/logo-argo.svg" width="28" alt=""> | Sync | Argo CD | Git is the source of truth. Argo CD syncs what was merged into the clusters. |
| <img src="assets/logo-k8s.svg" width="28" alt=""> | Run | Kubernetes | Workloads run on Kubernetes, on-premises and in the cloud. |

Along the way, AI agents help with reviews, tests and upgrades; people approve every step.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-tooling-night.svg">
  <img alt="Around the pipeline" src="assets/h-tooling-day.svg" width="100%">
</picture>

| | Tool | What I use it for |
|:-:|:--|:--|
| <img src="assets/logo-terraform.svg" width="28" alt=""> | Terraform | Infrastructure as code, reviewed and versioned like application code |
| <img src="assets/logo-grafana.svg" width="28" alt=""> | Grafana | Dashboards, and alerts that only fire when it matters |
| <img src="assets/logo-ai.svg" width="28" alt=""> | Agentic workflows | Agents that plan, change, test and review code, connected to the tools through open standards such as MCP |
| <img src="assets/logo-shield.svg" width="28" alt=""> | Security | Secret scanning in every pipeline, and hard limits on what agents may touch |
| <img src="assets/logo-terminal.svg" width="28" alt=""> | Languages and tools | TypeScript, Go, Python, shell, PHP; Neovim, tmux, zsh |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-built-night.svg">
  <img alt="Recently built" src="assets/h-built-day.svg" width="100%">
</picture>

- **Autonomous upgrade agents.** Software kept up to date, from the security advisory to a change
  ready for approval.
- **Review by a team of agents.** Before every merge request, independent agents check code,
  security and UI; a bug fix only counts once its new test fails on the old code.
- **Dependency updates on autopilot.** Agents sort the update merge requests, fix the ones that
  break the build and plan the release.
- **Security audits of code bases.** Scanners and AI reviewers combined into one report.
- **Guardrails for AI agents.** Nothing deleted for good, no cluster outside an allowlist without
  approval, and every new agent extension scanned before it runs.
- **Effort tracking for macOS.** Log your time in natural language.
- **An inventory system** built from microservices.
- **A documented homelab.** Private, rebuildable from its own notes.

<sub>Most of this lives in company or private repositories. Happy to talk about it.</sub>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-life-night.svg">
  <img alt="Outside work" src="assets/h-life-day.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/life-night.svg">
  <img alt="Outside work: family, tinkering at home, and sport: pull-ups, cycling, running and swimming" src="assets/life-day.svg" width="100%">
</picture>

Family first: my wife, our two kids and long walks. At home I fix what breaks:
**repair first, buy used second, buy new last.** And I keep moving, for fun, not for records.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-how-night.svg">
  <img alt="How I work" src="assets/h-how-day.svg" width="100%">
</picture>

- **Small changes, always reviewed.** Nothing reaches production without a second pair of eyes.
- **Automate the second time.** Once is an experiment, twice is a pattern.
- **Write it down.** No setup should depend on one person's memory.
- **Measure first.** Numbers before opinions, then optimise.
- **AI drafts, people decide.** Agents write, test and review; humans own the result.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-night.svg">
  <img alt="The family walking by" src="assets/footer-day.svg" width="100%">
</picture>

<p align="center">Say hi on <a href="https://www.linkedin.com/in/boulahboub">LinkedIn</a>.</p>
