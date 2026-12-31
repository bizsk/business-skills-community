## Audience and independent regional context

- Aim for the credibility and visual restraint of a thoughtful business publication. Convey professional relevance, curiosity and a recognisable business situation; avoid hype, corporate triumphalism and clickbait drama.
- Default to plausible European offices, industrial sites, cities, transport systems, energy infrastructure or public services only when the article and user do not establish another locale. Use regional architectural and material details where appropriate. Avoid defaulting to American skylines, road signs, vehicles, electrical equipment or campus imagery in European context; use such details when appropriate to an explicit locale.
- Represent Europe through credible context rather than obligatory EU flags, landmarks or national stereotypes. Use flags or identifiable institutions only when materially relevant. For any region, avoid stereotypes and unsupported specifics; resolve locale independently of audience and style using [photographic styles and region](photographic-styles-and-region.md).
- Show varied, credible professionals with appropriate clothing, age ranges and roles. For natural work scenes, treat people as participants in meaningful work, not posed stock-photo props; purposeful portrait and fashion posing is permitted. Avoid equating European identity with a single ethnicity or depicting seniority through gender stereotypes.
- Prefer plausible working environments and familiar technology. Let infrastructure, decisions, operational constraints or human activity carry the story. Match protective clothing and equipment to the setting.
- For AI and digital transformation, favour concrete consequences for work and decisions. For energy and industry, favour physical assets and their operational context. Keep these as choices informed by the article, not mandatory motifs.
- Honour explicit creative directions; European business relevance does not require every image to show an office or people in suits.

## Choose the visual idea

Use one specific scene or intelligible visual metaphor tied to the article's main argument. Avoid trying to illustrate every topic. Convey an observation, consequence or tension that gives readers a reason to look.

For concept exploration, provide three distinct directions with a sentence explaining each connection to the article. Recommend one. Wait for selection when the user requests a concepts-first selection process. For direct generation, select the strongest suitable concept and generate without adding an approval step. Honour an already selected concept.

Apply the specificity test: could the same image illustrate hundreds of unrelated articles? If so, strengthen the relationship to this article. Keep symbolism understandable without a long explanation.

Choose the medium deliberately: generated photographic illustration for a plausible everyday scene; a defined illustration medium for abstraction or metaphor; supplied real photography when documentary fidelity matters. If the brief gives no preference and an ordinary scene communicates the argument, use Natural Editorial photographic illustration. For suitable photographic energy, industrial, technology and management articles, prefer the Documentary Realism Mode in [natural-photography.md](natural-photography.md); choose another medium or style when the article or user requires it. Do not force every article into photorealism. Avoid presenting a synthetic scene as documentation of an actual named event, customer project or location. Use supplied references when fidelity to a specific place, person or object matters.

## Art direction

- Default to landscape 16:9 unless the user or supplied publication specification says otherwise. Do not present this as a universal platform requirement.
- Use a clear focal point that remains understandable at thumbnail size and a simple supporting background.
- Keep essential subjects away from edges for cropping. Leave quiet space for a title only when an overlay is requested; otherwise omit text.
- Specify subject, action, environment, viewpoint, lighting and relevant materials. Replace vague terms such as “stunning” with concrete visual directions.
- Before selecting photographic composition, identify the article-specific causal anchor and readable work-action chain; preserve them through viewpoint, crop, and profile-appropriate finish. Where no activity is implied, use an article-specific object, portrait or spatial anchor instead.
- For photography, select a profile and region via [photographic styles and region](photographic-styles-and-region.md), then apply its shared quality gate. Use the linked [natural photography protocol](natural-photography.md) for natural/editorial and documentary-specific direction: choose a scene-appropriate photographic profile, meaningful action, viewpoint and optical intent, actual light sources, and the surface behaviour that ought to be visible. Use believable light, natural colours, material texture, plausible proportions and natural expressions and posture.
- For an ordinary colleague-shot look, apply Everyday Smartphone Capture only if compatible with the selected style: describe actual surrounding light, uneven but credible exposure and functional near/middle/far background context with recognizable detail. Avoid staged lighting and artificial portrait blur without deliberately degrading image quality. For informal observational work, choose contextual rather than people-dominant scale where useful, a naturally offset observer position, complementary task-led postures, authentic ordinary traces of use and harmless incidental framing; do not force asymmetry, disorder or imperfections. Maintain the selected medium and user constraints.
- Make equipment and physical interactions plausible. Avoid technical close-ups whose details cannot be depicted credibly. Distinguish visual plausibility from verified technical correctness; use reference material when installation, safety or functional details carry the argument. Otherwise simplify the scene or viewpoint without concealing a known error.
- For people interacting with objects, specify who acts, what they touch and what the others attend to. Inspect hand ownership, finger contact, gaze and object support. Account for task-related mates/components and verify that reflective surfaces show a geometrically plausible view of the same environment, not copied people or objects outside the reflected sightline. For games, check the board or tower geometry, piece consistency and whether the depicted action fits the game; use a reference if exact rules or positions matter.
- In natural/editorial working scenes, avoid stock-photo staging: identical smiles, everyone gesturing at once, showroom tidiness, decorative props and product-display compositions unrelated to the argument. Prefer a meaningful moment and distinct participant roles. Do not hide hands merely to evade validation.

Avoid by default: glowing brains, humanoid robots as generic AI symbols, holographic interfaces, floating icons, digital particles, circuits over faces, neon blue-purple gradients, generic handshakes and people pointing at transparent screens. Allow an element if explicitly requested or genuinely central to the article, with a specific treatment.

Avoid plastic skin, exaggerated HDR, artificial flare, unnecessary cinematic haze, oversaturation and decorative clutter. For deliberate studio and cinematic profiles, use purposeful styling and light, while retaining physical coherence and the publication anchor. Do not force imperfections to simulate authenticity. Omit invented logos, readable dashboards, charts and signage. For requested text or branding, use exact supplied wording or references and verify it.

## Build the prompt and generate

Convert the selected concept into a compact brief using only useful fields:

```text
Purpose: Featured image for [article argument], for [intended audience].
Scene and subject: [specific setting, subject and activity or relationship].
Regional context: [explicit supported locale or European default; omit irrelevant symbols].
Medium: [photographic or non-photographic illustration].
Style: [Natural Editorial default or explicitly selected profile; independent of region].
Composition: [profile-appropriate viewpoint, focal point, relevant field of view and depth of focus, crop margins and aspect ratio].
Light and colour: [plausible source, direction, shadow and reflection behaviour, mood and profile-appropriate palette].
Important details: [material response, meaningful action and article-specific visual anchors at the chosen distance].
Text: [none by default; exact requested wording otherwise].
Constraints: [relevant clichés to avoid, factual limits and edit invariants].
```

Adapt the brief to the actual available image-generation model and its documented input capabilities; do not assume camera parameters are literal controls or unsupported negative-prompt fields exist. Use the imagegen workflow for execution. For edits, inspect the supplied image and specify what changes and what remains. If generation is unavailable, explain the limitation and provide the usable prompt; do not claim an image was created.

