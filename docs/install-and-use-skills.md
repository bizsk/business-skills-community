# Install and use Community skills

Last checked against vendor documentation: 31 December 2026. Release links and verification status updated: 1 January 2027.

This guide is for everyday users. A skill is a folder of reusable instructions and supporting files; the AI client determines how to load it. It is not a model, a connector or a grant of additional permissions.

## Skill catalogue and demonstrations

Community v0.3.0, published 1 January 2027, includes three skills by Robbrecht van Amerongen. Start with the one that matches your task. All downloads come from the [immutable release](https://github.com/bizsk/business-skills-community/releases/tag/v0.3.0); [latest stable release](https://github.com/bizsk/business-skills-community/releases/latest) is the entry point for future versions. Read the [licence](../LICENSE.md) and follow [the platform installation instructions](#1-download-the-right-package). All examples below are fictional practice prompts, not published model-performance evidence.

### Critical Thinking, Debate & Argumentation

**Version 0.2.0.** For team leaders, advisers, architects and professionals reviewing decisions. Frame the problem, challenge assumptions, evaluate evidence, compare alternatives, develop counterarguments or request interactive reasoning practice. The skill is advisory; it cannot establish that supplied facts are true or make decisions on your behalf.

**Demonstration: would you expand this AI pilot?** With the skill installed, use the same model in a fresh conversation:

> Use Critical Thinking, Debate & Argumentation. Our AI pilot reduced average quotation preparation time from ten days historically to seven days. Should we expand the pilot? Give a recommendation, assumptions and evidence still needed.

Then add:

> The pilot contained only standard quotations, whereas the historical group also included customised quotations. Reassess your recommendation. What would you compare before deciding?

Look for recognition of selection bias, a revised recommendation where justified, and proposed comparisons of like-for-like quotations, including quality and cost. Repeat without the skill in a fresh session with the same model, and compare the two original answers; retain any equal or worse result. This exercise cannot establish general effectiveness. A second use case is interactive training: ask for one question at a time about identifying assumptions.

### Content Featured Image

**Version 1.2.0.** For authors, editors and marketing professionals who want a visual that communicates the article’s argument. Choose concepts, a copyable prompt, image generation where available, or review of an existing asset. Natural Editorial is the default. Choose also Documentary Realism, Everyday Smartphone Capture, environmental portrait, glamour/fashion, sober synthetic conflict reportage, architecture, product/still life or cinematic photography. Select region independently (European context by default); do not infer a real location, identity or event. Non-photographic illustration remains available.

**Demonstration: preventive maintenance, without posed stock photography.** With the skill installed, ask:

> Use Content Featured Image. Write an image prompt only for an article about preventive maintenance. A technician identifies a small defect while a colleague records a finding. Make it look like a natural everyday phone photo in a credible European industrial environment, without posing or studio lighting. Do not generate an image.

Look for an article-specific scene, motivated gestures, functional-object orientation, completeness of paired items, mirror geometry where relevant, believable lighting and a clear focal point at thumbnail size. A generated photograph is an illustration, not proof of an actual site or event. Review or prompt requests do not authorize a new image. No guarantee of photographic origin, exact optical certification or independent native-client acceptance is made.

Runtime documentation: [skill instructions](../skills/content-featured-image/SKILL.md), [art direction](../skills/content-featured-image/references/art-direction-and-generation.md), [natural photography](../skills/content-featured-image/references/natural-photography.md), [photographic styles and regional context](../skills/content-featured-image/references/photographic-styles-and-region.md), [visual evaluation](../skills/content-featured-image/references/visual-evaluation.md).

### Hello World

**Version 0.1.0.** A deliberately small installation smoke test, useful before installing a more complex skill. In a new session explicitly request:

> Use the hello-world skill.

Expected marker: `Hello, World! [APM-COMMUNITY-HELLO-001]`. In a separate fresh session, send an ordinary greeting; it should not invoke the skill. Verify the installed files and skill activation as well. A model can reproduce a marker without loading a package. This is not a recorded independent invocation result.

**Need help?** See the [installation routes below](#2-choose-your-environment) and [repository README](../README.md) for verified package information and appropriate contact routes. Do not post confidential prompts or personal data in public issues.

## 1. Download the right package

Start at [GitHub Releases](https://github.com/bizsk/business-skills-community/releases). Choose the latest stable, published release (currently [v0.3.0](https://github.com/bizsk/business-skills-community/releases/tag/v0.3.0)); a draft, preview or file on main is not a stable release. Do not select GitHub's automatic Source code archives.

- `skill.zip`: all three individual skill folders, useful for preparing a single-skill upload or copying a folder locally.
- `business-skills-community-0.3.0.zip`: APM installation for Claude Code, GitHub Copilot and OpenAI Codex (tested with APM 0.35.1).
- `*-m365-copilot-0.3.0.zip`: one skill per ZIP, with SKILL.md at its root.
- `SHA256SUMS`: checksums of the five original ZIPs; `LICENSE.md`: usage terms.

The release includes Content Featured Image 1.2.0, Critical Thinking, Debate & Argumentation 0.2.0 and Hello World 0.1.0. All seven release assets were verified by anonymous download; see the [verification run](https://github.com/bizsk/business-skills-community/actions/runs/53114386195). Verify each original download before extracting it. On Linux/macOS, for example, put all five ZIPs and SHA256SUMS in the same folder and run `sha256sum --check SHA256SUMS` (use `shasum -a 256 -c SHA256SUMS` on macOS if needed). On Windows PowerShell, use `Get-FileHash -Algorithm SHA256 .\skill.zip` and compare the result with the matching line in SHA256SUMS. A checksum is not a signature.

For a **single-skill folder ZIP**, extract the verified native `skill.zip` into a temporary directory. Select one complete folder (e.g. `hello-world`), then compress that folder alone so the resulting archive contains `hello-world/SKILL.md`, its license and any supporting directories. Do not change the files or flatten references. Repeat for `content-featured-image` or `critical-thinking-debate-argumentation` if desired. The locally repackaged ZIP has a different archive hash and is not an official release asset. Use it only where the client accepts this layout.

## 2. Choose your environment

| Environment | Recommended route | Community verification |
| --- | --- | --- |
| OpenAI ChatGPT | Upload one skill folder ZIP | Vendor-documented upload; exact Community import open |
| Anthropic Claude (web/Cowork) | Upload one skill folder ZIP | Vendor-documented upload; exact Community import open |
| Microsoft 365 Copilot Chat / Copilot Studio | Individual M365 ZIP | Layout validated; exact native import open |
| Mistral Vibe Work | Create personal skill from original instructions and references | Vendor-documented editor; Community workflow open |
| Google Gemini CLI | Copy complete skill folder into workspace skills directory | Vendor-documented native loading; Community verification open |
| Google Gemini web app | Create a Gem with instructions and reference files | Manual adaptation, not equivalent to native Agent Skills |
| Codex, Claude Code, GitHub Copilot | Local APM bundle | Isolated APM installation tested for all three |
| Mistral Vibe Code | Copy complete skill folder into workspace skills directory | Vendor-documented native loading; Community verification open |

A vendor-documented feature is not proof that this particular release imports successfully. Availability also depends on account, workspace policy, client version and region. No live model behavior acceptance is claimed here.

## 3. OpenAI ChatGPT

[Official ChatGPT Skills help](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

1. In an eligible ChatGPT workspace, open **Plugins**, then the **Skills** tab.
2. Select **Add skill → Upload from your computer** (these controls were observed in the ChatGPT web interface on 1 January 2027). Keep a test skill personal; do not share it with a workspace.
3. Try the individually repackaged ZIP from section 1, starting with Hello World. Review the upload and security scan. Check that the skill is listed as installed and enabled; do not bypass a blocked or review-required upload.
4. Start a new chat and explicitly ask it to use `hello-world` (or select the installed skill where the UI offers a picker).
5. Repeat for Content Featured Image or Critical Thinking, only if no existing installation would be overwritten; test with the prompts in section 8.

If the ZIP is rejected, consult the current help or use the skill editor to add the unchanged instructions and supporting files if supported. Do not treat a manual recreation as a verified import. ChatGPT workspace skills and Codex installation are separate; do not assume automatic syncing. Eligible Business, Enterprise, Healthcare and Edu accounts may depend on administrator permissions. No need to install APM for the ChatGPT web interface.

## 4. Anthropic Claude

[Official Claude skills help](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Claude Code skills](https://code.claude.com/docs/en/skills)

1. Open Claude with the relevant skill creation permissions and code execution/file creation enabled where required.
2. In the current interface, choose **Plugins → Add → Upload plugin**. In the older interface, use **Customize → Skills → Create skill → Upload a skill**.
3. Upload the individually repackaged ZIP from section 1 containing one named skill folder; repeat for the other skills if needed. Check that it is enabled.
4. In a new conversation, ask Claude by name to apply the skill and try section 8.

For Claude Code, use the tested local APM route in section 7, or copy a complete skill folder into `.claude/skills/` in a disposable project. Invoke the installed skill by name or via its slash command. Web/Cowork and local Code availability may differ.

## 5. Microsoft Copilot

[Microsoft 365 Copilot Chat skills](https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills) · [Copilot Studio skill upload](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-add-existing) · [Agent Builder](https://learn.microsoft.com/en-us/plugins/agent-builder-add-skills)

### Microsoft 365 Copilot Chat

1. Download the individual M365 ZIP for your chosen skill. Unlike the native folder ZIP, this has SKILL.md directly at its root.
2. In Microsoft 365 Copilot, open **Plugins → Add → Upload** (some deployments use **Agents → More agents**, then **Add → Upload skill**).
3. Select the corresponding ZIP, complete the upload, and check its availability. Start a conversation and explicitly request the skill.
4. Use the prompts in section 8.

### Copilot Studio and Agent Builder

In Copilot Studio, open the relevant agent, go to **Build → Skills → Add skill → Upload a skill**, and upload the individual M365 ZIP. In Agent Builder, open the agent configuration, expand Skills and add the complete ZIP; test in the preview panel. These are agent-attached skills, not personal Chat skills.

Microsoft documents an instruction-size limit below 20,000 characters for Agent Builder. Critical Thinking 0.2.0 is approximately 20,600 characters including front matter (its instruction body is also slightly above 20,000 characters). It may be rejected in that surface. Try Hello World first; do not shorten the approved release silently or assume Chat uses the same limit. A compatible reduced variant would need separate review and publication.

This is not a guide for consumer Microsoft Copilot. For GitHub Copilot (development), use section 7 instead.

## 6. Mistral and Google Gemini

### Mistral Vibe Work (web)

[Official Vibe Work skills guide](https://docs.mistral.ai/vibe/work/web/skills) · [Vibe Code skills](https://docs.mistral.ai/vibe/code/cli/skills)

1. Extract the verified native ZIP and select a skill folder.
2. In Vibe Work, open **Context → Skills → New Skill**.
3. Enter the original skill name/description from its SKILL.md front matter and copy the Markdown instructions into the editor. Add the supporting files and folders, keeping their names and relationships wherever supported.
4. Create the skill as a personal skill and enable it; do not share outside your licensed scope.
5. Start a fresh task and explicitly select it with the slash picker or ask by name. Check the activation indication and run section 8.

This is editor-based recreation, not a verified ZIP upload. If the editor cannot keep the references, use Vibe Code instead rather than silently dropping them.

Vibe Code natively discovers Agent Skills. In a trusted disposable project, copy the complete skill folder into `.vibe/skills/` or `.agents/skills/`. Use `/skills` to check discovery and `/reload` if necessary. Invoke `/hello-world`, `/content-featured-image` or `/critical-thinking-debate-argumentation`.

### Google Gemini CLI (native Agent Skills)

[Official Gemini CLI guide](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/using-agent-skills.md)

1. Extract the verified native ZIP.
2. Create `.gemini/skills/` in a disposable Gemini CLI project.
3. Copy the complete selected skill folder into it, e.g. `.gemini/skills/hello-world/SKILL.md`.
4. Start Gemini CLI and run `/skills list` (or `/skills reload` if necessary). Enable the skill if needed; review activation permissions.
5. Ask Gemini to use the specific skill by name and run section 8.

Gemini CLI supports remote skill installation, but this Community repository's direct remote resolution has not been independently accepted. Prefer copied files from the verified published ZIP.

### Google Gemini (web app): Gems

[Official Gemini Gems help](https://support.google.com/gemini/answer/15146780)

1. In the Gemini web app, open **Settings → Gems → New Gem**.
2. Name the Gem after the chosen skill and copy the original skill instructions into its instructions field.
3. Add the reference files using the Gem's Knowledge section where supported; preserve the license with your local copy and retain names.
4. Save the Gem and test in a new conversation. If a reference is missing or a size limit prevents full instructions, do not claim equivalence.

Gems offer reusable instructions but this manual adaptation is not the same as native SKILL.md discovery and progressive loading. No native Community ZIP import for Gemini web is claimed.

## 7. APM for local development clients

For Claude Code, GitHub Copilot and OpenAI Codex, the published v0.3.0 three-skill bundle was tested with APM 0.35.1. Install in a disposable project, using one target per project:

```sh
apm install ./business-skills-community-0.3.0.zip --target claude
apm install ./business-skills-community-0.3.0.zip --target copilot
apm install ./business-skills-community-0.3.0.zip --target codex
```

See the [APM installation instructions](../README.md#install-an-apm-bundle) and [APM bundle documentation](https://github.com/microsoft/apm/blob/v0.35.1/docs/src/content/docs/consumer/deploy-a-bundle.md). Inspect the installed files and skill list, open a fresh session in that project and explicitly invoke the desired skill. Direct Git installation and Skills.sh discovery are separate experimental routes; local APM success does not prove them.

## 8. Verify that a skill works

Start with Hello World, an installation smoke test, and then use the real workflow.

- Explicit request: "Use the hello-world skill." Expected marker: `Hello, World! [APM-COMMUNITY-HELLO-001]`.
- Negative control in a separate chat: say "Hello". The skill should not be invoked merely for an ordinary greeting.
- Critical Thinking: "Use Critical Thinking, Debate & Argumentation. Our pilot cut standard quote preparation from ten days to seven. What evidence should we seek before extending it to all quotes?" Look for questions about scope, evidence, rival explanations and uncertainty; not a claim that all quotes improved.
- Training: "Use Critical Thinking, Debate & Argumentation to train me on identifying assumptions. Ask me one question at a time." Expect an interactive exercise rather than a complete quiz dump.
- Content Featured Image: "Use Content Featured Image. Write a prompt only for a natural everyday phone photograph illustrating preventive maintenance: a technician checks an asset while a colleague records a finding. Do not generate an image." Expect an article-specific photographic prompt, physically plausible interactions, and no generated image.

Check the client actually lists and activates the installed skill when possible; a model can imitate a marker without loading a package. For a native import test, use a personal test account or disposable workspace/project where possible. Confirm no same-name skill is already installed; do not overwrite or share existing skills. Record the client/surface and version if reported, date, exact release and skill version, original checksum and repackaged ZIP hash if applicable, UI import/security result, file inventory, activation indication, explicit-invocation result and negative control in a separate chat. Distinguish an observed UI import from an invocation, structural ZIP validation and editor-based recreation. A successful import is not proof of decision quality.

For updates, download a new authorized release, verify it, replace or disable the old version within the client, and repeat these checks. If an update fails, restore the previous verified release. Do not overwrite another unrelated skill with the same name.

## License and security

Read the [Free Community License 1.0](../LICENSE.md). Personal and internal business use is allowed subject to its terms; external redistribution, resale and hosted product access require separate permission except as allowed by the license. Review files, administrator settings and permissions; do not send confidential work data to an unapproved client to test installation. Skills do not grant access to data or connectors. See the [security policy](../SECURITY.md).
