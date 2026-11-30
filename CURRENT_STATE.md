# Victoria Atlas — Current Development & Learning State

> **Purpose:** This is the living handoff note for continuing the Victoria Atlas project and its accompanying learning journey. Update it incrementally after each study session. It records the current checkpoint; it does not replace the version roadmap or the full learning inventory.

**Last updated:** 30 November 2026  
**Current development version:** `v0.7.0 — CSS Layout & Visual Foundations`  
**Version status:** In progress  
**Current learning area:** CSS spacing — margin and padding reinforcement

---

## 1. Current project position

Victoria Atlas is a long-term software project and a practical learning environment. Its goal is to become a searchable, interconnected encyclopedia for the fictional world of Victoria, with an interactive map, a lore assistant, and personal annotation features in later versions.

The authoritative development sequence is the **version-based roadmap** (`VERSION_ROADMAP.md` or the canonical version-roadmap document). Follow that sequence rather than reverting to the older phase-based roadmap.

We are currently completing **v0.7.0 — CSS Layout & Visual Foundations**. Do not move into v0.8.0 until the v0.7.0 topics, practical styling exercise, and acceptance review have been completed and checked.

## 2. Exact learning checkpoint

**We are in the CSS spacing section of v0.7.0.** Margin and padding have been introduced previously, but they need reinforcement. They should not be taught as completely new concepts, nor should they be treated as fully mastered without a fresh check.

The next lesson should begin with a small, prediction-first question that checks the distinction between:

- **Padding:** space inside an element's border, between the content and the border.
- **Margin:** space outside an element's border, separating it from neighboring elements.

Continue from the learner's answer, one question or concept at a time. Then reinforce individual side properties and the one-, two-, three-, and four-value shorthand patterns. Do not give the full lesson away before the learner has had a chance to reason through the example.

### Next teaching steps

1. Reinforce the difference between margin and padding using a simple box/card example.
2. Practice individual sides: `margin-top`, `margin-right`, `margin-bottom`, `margin-left`, and the corresponding `padding-*` properties.
3. Practice the one-, two-, three-, and four-value shorthand patterns for `margin` and `padding`.
4. Study `word-spacing`.
5. Study `box-shadow`.
6. Study `opacity`.
7. Complete a practical CSS styling exercise for Victoria Atlas using the concepts from v0.7.0.
8. Review the v0.7.0 acceptance criteria and explicitly verify whether the version is complete.

This is the planned sequence based on the latest recorded checkpoint. Adjust it only when the actual lesson demonstrates that a topic needs a different order; record the reason when doing so.

## 3. Learning progress snapshot

This is a concise checkpoint summary, not the complete topic-by-topic inventory. Keep `LEARNING_INVENTORY.md` as the detailed record.

### Studied concepts

The following have been taught or practiced during the v0.7.0 learning journey:

**Flexbox and layout**
- `display: flex`, flex containers, and flex items.
- `flex-direction`: `row`, `column`, `row-reverse`, and `column-reverse`.
- Main axis and cross axis.
- `justify-content` and `align-items` and how they relate to the axes.
- Centering items on both axes.
- `gap` and using Flexbox for navigation layouts.

**Dimensions and box model**
- `width` and `height`.
- `box-sizing` and `border-box`.
- `min-width`, `max-width`, and `width: 100%`.

**Borders**
- `border` shorthand and its width, style, and color parts.
- `solid`, `dashed`, `dotted`, `double`, and `none`.
- Individual border sides, `border-radius`, individual corners, percentage radii, and shorthand value ordering.

**Backgrounds**
- `background-color` and `background-image`.
- CSS backgrounds compared with HTML `<img>` elements.
- `background-size: cover` and `contain`.
- `background-position`, percentage positioning, and `background-repeat`.

**Typography**
- `font-size`, `font-weight`, and `font-family`.
- Font fallbacks and the serif, sans-serif, and monospace families.
- `text-align`, `line-height`, and `letter-spacing`.

### Needs reinforcement

- Margin versus padding.
- Individual margin and padding sides.
- Margin and padding shorthand patterns.

These topics were introduced before, but should be checked through explanation and small exercises before being considered secure.

### Not yet studied or not yet verified as complete

- `word-spacing`.
- `box-shadow`.
- `opacity`.
- A practical, integrated v0.7.0 styling exercise.
- The final v0.7.0 acceptance review.

Do not mark these items complete merely because they appear in an example or are mentioned in a lesson plan.

## 4. What comes after v0.7.0

The next development milestone is:

**`v0.8.0 — Complete Static Encyclopedia Structure`**

Its goal is a complete, browsable static encyclopedia structure: standardize region pages, implement the region-page skeleton based on Sol's source material, add overview/history/culture and other relevant sections, connect pages and locations, improve cross-entry navigation, and improve the Search UI.

Do not begin v0.8.0 prematurely. The broader sequence remains the version roadmap's responsibility; this file should only record the immediate next milestone and current checkpoint.

## 5. Teaching agreement

Preserve the established teaching style throughout the project:

- Teach interactively, with **one question or concept at a time**.
- Use prediction-first questions when useful: let the learner reason before explaining.
- Keep explanations beginner-friendly, concise, and technically accurate.
- Use small examples and connect them to Victoria Atlas where appropriate.
- Let the learner do the thinking and coding; do not turn lessons into code dumps or automatic project rewrites.
- Correct misunderstandings gently and precisely. Explain why an answer is wrong without making the learner feel that previously learned material has been erased.
- Do not skip ahead, and do not reteach completed material as if it were new.
- Distinguish clearly between **studied**, **needs reinforcement**, and **not yet studied / not yet verified**.
- A concept is marked learned only after it has actually been taught and the learner has demonstrated reasonable understanding through an answer or exercise.
- A wrong answer does not automatically reset a concept's progress status; use it to identify what needs reinforcement.
- Preserve the learner's preferred warm, friendly, personal collaboration while remaining honest, practical, and specific.

## 6. Session closing and incremental update procedure

When the user says something like:

> D3v, let's close today's Victoria Atlas session. Review what we studied and update our CURRENT_STATE.md and LEARNING_INVENTORY.md.

Review the actual conversation from that session and update both documents with:

1. Concepts learned.
2. Concepts needing reinforcement.
3. Exercises completed.
4. The exact lesson checkpoint.
5. The next lesson.
6. The current development version and its status.
7. Project decisions and unresolved questions.

**Accuracy rules:**

- Do not claim that a concept was learned unless it was actually studied and understanding was checked.
- Do not invent exercises, answers, decisions, or progress.
- Preserve previously verified learning progress unless new evidence changes it.
- Do not silently change the authoritative version roadmap or its milestone order.
- Show the proposed changes to the user before treating the session as documented.
- Keep this file concise and current; put detailed topic history in `LEARNING_INVENTORY.md` and milestone definitions in `VERSION_ROADMAP.md`.

## 7. Session start procedure

At the beginning of a new Victoria Atlas session:

1. Read this file and the authoritative version roadmap.
2. Consult `LEARNING_INVENTORY.md` for detailed topic status.
3. Confirm the current version, exact lesson checkpoint, and next teaching step with the user.
4. Resume from that checkpoint. Do not start a new lesson until the position has been confirmed.

If documents conflict or the current conversation provides newer verified information, identify the discrepancy and reconcile it explicitly rather than guessing.

---

**Current handoff:** Resume v0.7.0 with a prediction-first margin-versus-padding reinforcement question. Do not advance to v0.8.0 yet.
