# Business Skills Community

Practical AI agent skills for everyday professional work. Use them to challenge assumptions, evaluate evidence, build stronger arguments, practise reasoning and develop credible editorial images with your AI assistant.

The Community collection is free for personal and internal business use under the [Free Community License 1.0](LICENSE.md). Download the reviewed, versioned skill packages below. The repository also contains generated runtime-only files. Use the immutable release ZIPs for supported distribution; direct remote installation remains unverified.

**[Download the current collection — Community v0.3.0](https://github.com/bizsk/business-skills-community/releases/tag/v0.3.0)** · Published 1 January 2027.

## Skills included in Community 0.3.0

| Skill | Version | What it helps you do |
| --- | --- | --- |
| **Critical Thinking, Debate & Argumentation** | 0.2.0 | Frame the right problem, test assumptions and competing explanations, evaluate logic and evidence, construct arguments, debate alternatives and make better-informed decisions under uncertainty. Includes interactive critical-thinking training. |
| **Content Featured Image** | 1.2.0 | Develop, prompt, generate and review credible, article-specific editorial covers; nine photographic styles and independent region selection, with physical-plausibility and exact-asset checks. |
| **Hello World** | 0.1.0 | A small installation and invocation test to help verify that a client can discover and use a skill. |

## Explore the skills and try a demonstration

### Try Critical Thinking

[Critical Thinking, Debate & Argumentation — product guide and demo](docs/install-and-use-skills.md#critical-thinking-debate--argumentation): challenge a seemingly successful AI pilot using a fictional quotation case.

### Try Content Featured Image

[Content Featured Image — product guide and demo](docs/install-and-use-skills.md#content-featured-image): develop a credible editorial image prompt and review physical plausibility.

### Try Hello World

[Hello World — product guide and smoke test](docs/install-and-use-skills.md#hello-world): check your installation with an explicit invocation and a negative control.

New to agent skills? Start with [the skill catalogue and demonstrations](docs/install-and-use-skills.md#skill-catalogue-and-demonstrations). For the editorial background, see [Pragmatic Thinking — AI agent skills](https://amerongen.me/skills/). All official downloads are attached to GitHub Releases; no separate website hosts the packages.

Community v0.3.0 is a published, stable, immutable release. The earlier [v0.2.0 release](https://github.com/bizsk/business-skills-community/releases/tag/v0.2.0) remains available.

## Download and install

See the [platform installation and usage guide](docs/install-and-use-skills.md) for ChatGPT, Claude, Microsoft Copilot, Mistral Vibe, Google Gemini and local development clients. It distinguishes vendor-documented features from tested Community installs.

Use the attached assets from the [immutable Community v0.3.0 release](https://github.com/bizsk/business-skills-community/releases/tag/v0.3.0), not GitHub's automatically generated source archives.

| Package | Intended client |
| --- | --- |
| [APM bundle (all three skills)](https://github.com/bizsk/business-skills-community/releases/download/v0.3.0/business-skills-community-0.3.0.zip) | Claude Code, GitHub Copilot, OpenAI Codex |
| [Native multi-skill ZIP](https://github.com/bizsk/business-skills-community/releases/download/v0.3.0/skill.zip) | Clients supporting this native skill ZIP layout; confirm compatibility before importing |
| [Content Featured Image Microsoft 365 Copilot ZIP](https://github.com/bizsk/business-skills-community/releases/download/v0.3.0/content-featured-image-m365-copilot-0.3.0.zip) | Supported Copilot Chat / Copilot Studio skill upload |
| [Critical Thinking Microsoft 365 Copilot ZIP](https://github.com/bizsk/business-skills-community/releases/download/v0.3.0/critical-thinking-debate-argumentation-m365-copilot-0.3.0.zip) | Supported Copilot Chat / Copilot Studio skill upload |
| [Hello World Microsoft 365 Copilot ZIP](https://github.com/bizsk/business-skills-community/releases/download/v0.3.0/hello-world-m365-copilot-0.3.0.zip) | Installation smoke test for supported Copilot clients |

Check the files against the release's [SHA256SUMS](https://github.com/bizsk/business-skills-community/releases/download/v0.3.0/SHA256SUMS). If you download all five ZIPs into the same directory, run `sha256sum --check SHA256SUMS`. These checksums detect changes; they are not signatures. Read the attached [LICENSE.md](https://github.com/bizsk/business-skills-community/releases/download/v0.3.0/LICENSE.md) before installation.

## Install an APM bundle

With APM 0.35.1 installed, use a new disposable project and the downloaded local ZIP. Choose one target:

```sh
apm install ./business-skills-community-0.3.0.zip --target claude
apm install ./business-skills-community-0.3.0.zip --target copilot
apm install ./business-skills-community-0.3.0.zip --target codex
```

This is local bundle deployment, not a direct Git dependency. See the [APM v0.35.1 documentation](https://github.com/microsoft/apm/blob/v0.35.1/docs/src/content/docs/consumer/deploy-a-bundle.md).

Once installed, explicitly invoke `content-featured-image` for editorial image concepts, prompts or review, or `critical-thinking-debate-argumentation` to examine a decision or practise argumentation. An explicit training request is intended to produce one question at a time. For the Hello World smoke test, explicitly invoke `hello-world`; the expected response is `Hello, World! [APM-COMMUNITY-HELLO-001]`. An ordinary greeting should not invoke it. A response marker alone does not establish installation provenance or successful distribution.

### What has been verified?

- Package integrity, archive layouts, 39 regression tests and all seven anonymous immutable-release asset downloads, including five ZIPs, the license and checksum receipt.
- Isolated APM 0.35.1 installations of all three skills for Claude Code, GitHub Copilot and OpenAI Codex. See the [main CI run](https://github.com/bizsk/business-skills-community/actions/runs/53110771990) and [release verification run](https://github.com/bizsk/business-skills-community/actions/runs/53114386195).
- Native ZIP layouts have been checked structurally. See the installation guide for native-client verification status. APM installation is not proof of live model behavior, learning or decision efficacy.

See the [release notes](https://github.com/bizsk/business-skills-community/releases/tag/v0.3.0) for exact versions, assets and verification evidence. Do not assume that a client supports the native multi-skill layout solely because the archive validates.

## Direct-installation format

The released hybrid 0.3.0 runtime layout retains the two skills from v0.2.0 and adds Content Featured Image 1.2.0, with a dependency-free collection manifest. The two retained skill versions are unchanged.

The loose files are checked byte-for-byte against the archive members and the frozen three-skill inventory. Use the immutable v0.3.0 ZIP release as the supported installation route. Direct remote APM resolution, public Skills.sh discovery and native-client acceptance require separate verification. A branch, manifest or successful validator is not a release or evidence of platform compatibility.

## License and scope

Read [Free Community License 1.0](LICENSE.md) before downloading or installing. The Community skills are free for personal and internal business use, including ordinary paid work and internal adaptations, subject to the license terms. Standalone resale, external redistribution and hosted access to the skill as a product require separate permission. This is not an open-source license.

Only the authorized [immutable release notice](https://github.com/bizsk/business-skills-community/releases/tag/v0.3.0) identifies the exact licensed materials: original skill instructions, accompanying public operational Markdown references (including the embedded interchange schema), minimal interface metadata, package manifests/lock and the installation instructions at the release commit. Private development material, premium products, validation/CI infrastructure and third-party material are outside the grant. External research is cited or linked, not redistributed.

This repository distributes reviewed ZIP archives and a generated runtime-only layout, not canonical development sources. A version in a filename alone does not establish formal release authorization. Previous releases remain available in [GitHub Releases](https://github.com/bizsk/business-skills-community/releases), including [v0.1.0](https://github.com/bizsk/business-skills-community/releases/tag/v0.1.0).

Learn more or contact [Robbrecht van Amerongen](https://amerongen.me/) about separate permissions. See the [security policy](SECURITY.md) and [publication process](docs/publication-process.md).
