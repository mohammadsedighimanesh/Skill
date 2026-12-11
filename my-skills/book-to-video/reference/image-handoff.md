# Image handoff — پرامپت برای Codex یا ابزار تصویر

Use generated images only when code cannot draw the visual well. One Markdown file per image in `chXX/04_prompts/IMG_<episode>_<nn>.md`, and an index `04_prompts/README.md` listing all of them with status.

## Template (copy exactly, fill every field)

```markdown
# IMG_E01_03 — <short Persian title>

## دستور برای Codex (کپی کنید)
Generate one image with your image tool using the prompt below.
Save it exactly as: <ABSOLUTE PATH>\chXX\assets\generated\IMG_E01_03.png
Size: 1920x1080 (16:9), PNG. Do not add any text, letters, logos or watermarks.
If you cannot generate images, say so and stop; do not substitute a different file.
After saving, print the file path and its pixel size.

## Prompt (English)
<subject, composition, viewpoint, lighting, palette hex codes from the series bible, style keywords, empty area for overlays (e.g. "left third empty, dark")>

## Negative
text, letters, watermark, logo, extra limbs, clutter, photorealistic faces (if not wanted), …

## Consistency
Series bible palette: … ; style: … ; same character/object as IMG_E01_01 (attach that file as reference if the tool supports it).

## Use in the video
Shot S07 (lines L14–L16), seconds ~38–46; overlays on top: label «…» on the right; slow push-in.
```

## Rules
- Text in images is always added later in Remotion (Persian text from image models is unreliable).
- Leave space for overlays and keep the subtitle band (bottom 22%) calm and dark/light enough for subtitles.
- Paid tools (Higgsfield, Pollo, etc.): list the images and the estimated credits, get a clear yes, generate only the approved ones, no automatic retries.
- After the files arrive: open each, compare to the prompt and palette, write PASS / FAIL in the README index. A missing file blocks the shots that need it.
