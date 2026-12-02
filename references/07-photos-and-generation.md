# Photos and AI images (Phase 5)

Start **after** the deck draft exists, so you know exactly which slots need photos. Diagrams, maps and the real
case-study figures cover most slides; photos are for mood and real equipment.

## 1. Tell the student exactly what you need (keep it to 3–5 slots)
| Slot | Kind | What to find |
|---|---|---|
| Title | mood photo | the real landscape/place of the case (not a generic stock scene of the wrong region) |
| System | technical photo | the actual instrument model used in the case (vendor product photo) |
| Deployment | technical photo | the installation (e.g., pipe in a trench with the fiber duct beside it) |
| (optional) Threat / context | photo | e.g., excavator near a pipeline marker |
Explain: no background photos are needed (the brand uses solid colours and the matrix).

## 2. Give clickable searches
Run `python scripts/search_links.py "<query 1>" "<query 2>" ... --arabic "<ar query>"` and paste the Markdown it
prints. Each line links Google Images filtered to large images, plus a "free" link (Creative Commons). Only a few
searches per slot — the student was overwhelmed by 30+ links in the worked example. Include Arabic queries for
Saudi places.

## 3. Review what they drop in `Photos/`
- `python scripts/photo_contact_sheet.py Photos/ <scratch>/sheets/` → numbered contact sheets (12 per sheet) with
  size; look at each sheet; open the best candidates larger.
- For each photo decide: **use** (where, how cropped) · **fix** (crop, tone, remove a small logo) · **reject**
  (watermark like Alamy/Shutterstock, too small < ~1000 px for hero use, wrong place, AI-looking when presented
  as real, infographic with typos) · **redraw** (maps, diagrams and infographics: redraw them in brand style
  rather than pasting low-res web graphics).
- Tell the student which ones you used, where, and why the others were not.
- Credit sources on the last slide (e.g., "title photo: Saudi Press Agency").

## 4. Generate what's missing (Gemini or another tool)
Write one prompt per gap, saved to `Photos/_Gemini prompts.md` with: the file name to save as, which reference
photo to attach, and the prompt. Prompt recipe:
> Photorealistic photograph, 16:9, 4K. <scene with concrete objects, materials, positions>, <place and terrain>,
> <light>, <camera position>. Natural colours, real-photo texture. No people (or: workers only far away), no text,
> no logos, no watermarks.
Attach a **real reference photo** of the place (e.g., a frame from the case study) for terrain/light.

Review the result like any photo. If something is wrong, write an **edit prompt** ("Edit this image. Remove X…
Move Y… Keep everything else the same…"). If two edit rounds fail (generators struggle with precise placement),
use the image with an honest caption ("AI illustration · real duct: 15–30 cm above-right of pipe") and keep the
exact fact in the slide text and diagram.

Every AI image gets a visible caption "AI illustration".
