# Integrating with an LMS (Moodle)

The simulator was deployed in UNITEN's Moodle-based LMS (Brighten). The approach works in any Moodle site, and in most LMSs that allow iframes.

## 1. Host the file once
Upload `index.html` (renamed if you like, for example `ptk40a-simulator-lab.html`) as a **File** resource in the course. Open it and copy its URL, which will look like this:

```
https://<your-moodle>/pluginfile.php/<context-id>/mod_resource/content/1/ptk40a-simulator-lab.html
```

- Leave the File activity **visible**. If you hide it, students get "access denied" inside the embedded pages. To keep it off the course page, use *Make available but don't show on course page* (stealth).
- When you upload a new version to the same File activity, the URL keeps working.

## 2. Embed one lab per weekly topic
Every lab has its own address. Add `#embed-` and the lab id to the end of the URL:

| Topic | Address suffix |
|---|---|
| Demo experiment (this repository) | `#embed-lab-demo` |
| Course version: Lab Preview | `#embed-lab-preview` |
| Course version: Experiments 1–7 | `#embed-lab-1` … `#embed-lab-7` |
| Any lesson | `#embed-<lesson-id>`, e.g. `#embed-lcd-16x2` |

In the topic, add a **Page** (or a Label or Text block), switch the editor to HTML view and paste:

```html
<iframe src="https://<your-moodle>/.../ptk40a-simulator-lab.html?v=2#embed-lab-3"
        style="width:100%;height:1700px;border:0"
        allow="autoplay; clipboard-write"
        title="PTK40A simulator: Experiment 3"></iframe>
```

- **Height 1700px** fits the embed layout: board on top, procedure on the left and code on the right below it. On phones the content stacks and scrolls inside the frame.
- **`?v=2`** is a cache-buster. After uploading a new version, change it to `v=3` so browsers fetch the new file instead of a cached copy.
- If your Moodle strips iframes, use a **URL** resource with *Display: Embed* instead.

## 3. What students see
In embed mode the site navigation is hidden. The page shows the lab title, the board, and the step-by-step procedure next to the code editor. Steps load their programs and set jumpers automatically. **Complete session** appears only when every step is ticked off, and the lab's title bar then shows ✓ complete.

## 4. Progress tracking: current limits and options
Ticks and completion are stored in the student's browser (`localStorage`). They persist on that device but are **not reported to the LMS gradebook**. Ways to record completion in the LMS:

1. **Moodle Checklist or activity completion.** Add a Checklist activity per lab that mirrors the steps, or require students to submit a screenshot of the completed session. This needs no code.
2. **SCORM packaging.** Wrap each lab as a SCORM 1.2 package that reports `cmi.core.lesson_status = completed` when the session is completed. Moodle then records it automatically.
3. **LTI.** For a fuller integration with per-student state on a server, LTI 1.3 is the standard route.
