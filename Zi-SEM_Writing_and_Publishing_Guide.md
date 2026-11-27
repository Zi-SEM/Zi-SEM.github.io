# Zi-SEM Writing, Listing, and Publishing Guide

**Project:** Zi’s Structural Engineering & Mechanics (Zi-SEM)  
**Website:** https://zi-sem.github.io/  
**Purpose:** Prevent recurring Quarto listing/HTML failures while maintaining technically sound bilingual engineering articles.  
**Updated:** 2026-11-27 (source audit; local Quarto render pending)

---

## 1. What went wrong, and what we learned

During October 2026, the Korean homepage (`index-ko.qmd`) repeatedly rendered with Pandoc warnings such as `Div ... unclosed` and literal `:::` markers in the generated HTML. The generated file existed, but some listing cards were malformed. Dates such as `2026-09-29` were interpreted as nested ordered lists instead of dates.

The decisive controlled tests were:

| Test | Result |
|---|---|
| Remove the entire `listing:` configuration | No div warnings |
| Keep only one listing | No div warnings |
| Keep two listings | 6 div warnings |
| Keep five listings | 32 div warnings |
| Change listing `type: default` to `type: grid` | Warnings remained |
| Keep five listings but exclude `date` from displayed fields | No warnings |
| Inspect the resulting test HTML | 0 literal `<p>:::</p>` markers, 5 listing containers, 9 cards |
| Apply the same fields to the actual Korean homepage | Rendered without warnings |
| Render the English homepage without modification | Rendered without warnings |

**Confirmed practical fix:** Explicitly define the displayed listing fields on the Korean homepage, omitting `date`, while retaining date-based sorting.

**Important limitation:** These tests isolate the *displayed date field* as the effective trigger in this site's Quarto 1.10.18 configuration. They do **not** conclusively establish whether the underlying defect is in Quarto, Pandoc, a template, metadata formatting, or an interaction among them. Do not claim that every Quarto 1.10.18 site has this bug.

**Engineering lesson:** A successful build is not equivalent to a structurally correct result. Validate the output, not only the process exit status.

---

## 2. Site architecture: preserve it

The English Quarto site is the technical master; the Korean page is an independently written adaptation based on the same verified engineering argument.

- English homepage: `index.qmd`
- Korean homepage: `index-ko.qmd`
- English article: `posts/article-slug/index.qmd`
- Korean article: `posts/article-slug/index-ko.qmd`
- Article figures: `posts/article-slug/Fig01.png`, `Fig02.png`, etc.
- Site styling: `styles.css`

Keep the existing site taxonomy unless there is a deliberate, reviewed migration:

| Research area / listing | English category | Korean category |
|---|---|---|
| Offshore | `Offshore Wind Energy` | `해상풍력` |
| Digital | `Digital Transformation & AI` | `디지털전환과 AI` |
| Concrete | `Concrete & Materials` | `콘크리트와 재료` |
| Computational | `Computational Mechanics & Fracture` | `계산역학과 파괴` |
| Mechanics | `Engineering Mechanics` | `공학역학` |

Current navigation: Research & Innovation / 연구와 기술; Engineering Mechanics / 공학역학 (includes Z Diagram); Engineering Perspectives / 공학 이야기; Cartoon Logs / 카툰 일기; Beyond Engineering / 공학 밖의 이야기 (includes LaTeX & Writing); About / 소개. Retain legacy landing pages and URLs. Do not casually rename sections. The four research areas remain unchanged.

**Category matching is exact in practice:** Verify the category string in each article's YAML against the homepage's `include.categories` setting. A typo or a renamed category can make a valid article disappear from its listing.

---

## 3. Safe homepage listing configuration

### 3.1 Korean homepage: use the tested explicit fields

For **each** of the five listing definitions in `index-ko.qmd`, retain the existing `id`, `contents`, `sort`, category filter, and UI settings. Use this pattern:

```yaml
listing:
  - id: offshore
    contents: posts/*/index-ko.qmd
    type: default
    fields: [image, title, subtitle, description, author]
    sort: "date desc"
    include:
      categories: 해상풍력
    sort-ui: false
    filter-ui: false
```

Apply the same `fields` line to `digital`, `concrete`, `computational`, and `mechanics`, using their established category strings.

**Do not add `date` back to these displayed fields without a controlled regression test.**

`sort: "date desc"` is intentionally preserved: articles can be sorted by publication date without showing the date on the listing card. The date should still be recorded correctly in article metadata.

### 3.2 English homepage: do not fix what is not broken

The existing English homepage (`index.qmd`) rendered without warnings with its original `type: default` listings. Leave its configuration unchanged unless a new test demonstrates a problem. Do not automatically copy the Korean workaround into the English file.

### 3.3 Preserve listing insertion points

The homepage body contains matching listing insertion divs:

```markdown
::: {#offshore}
:::

::: {#digital}
:::

::: {#concrete}
:::

::: {#computational}
:::

::: {#mechanics}
:::
```

Each ID must match the corresponding `listing[].id`. Keep each opening and closing fence paired. Never remove only one side of a fenced div when testing a hypothesis.

### 3.4 Avoid accidental YAML or Markdown damage

- Use spaces for YAML indentation; do not use tabs.
- Preserve `---` front-matter boundaries.
- Quote values when punctuation might make YAML ambiguous.
- Keep a blank line between major Markdown blocks and fenced divs.
- Preserve UTF-8 encoding, preferably **without BOM**, when generating test files using PowerShell.
- Avoid broad global replacements that might alter unrelated occurrences.
- Preserve the bilingual navigation/button and the Explore links when editing homepage content.

---

## 4. Article writing rules

### 4.1 Begin with an engineering question

For research-explanation articles within Research & Innovation, use this reasoning sequence:

**Problem → Why it matters → Limitation → Physical mechanism → Method and results → Engineering interpretation → Practical implication**

For Engineering Mechanics articles:

**Physical problem → Reasoning → Equation → Interpretation → Engineering meaning**

The recurring question is: **Why does this result make engineering sense?**

Distinguish source-supported findings from the author's interpretation and from recommendations. Never invent numerical results, validation metrics, or experimental conditions. Preserve uncertainties and limitations.

### 4.2 English is the technical master

Establish technical definitions, symbols, equations, references, figures, and limitations in `index.qmd` first. Check the mechanics before adapting the article into Korean.

### 4.3 Korean is an adaptation, not a literal translation

Write as if 지광습 originally explained the subject in Korean. Prefer concrete observations, direct questions, and physical reasoning. Avoid generic introductions and abstract-like promotional language.

If the Korean adaptation reveals a technical mistake, correct the English master first, then revise the Korean version.

For Korean article metadata, use the author name **지광습** and `lang: ko`. Use `Goangseup Zi` for English articles. Confirm Korean labels and dates in rendered output.

### 4.4 Mathematical notation and figures

For Quarto article source:

- Inline math: `$...$`
- Display math: `$$...$$`
- Avoid `\(...\)` and `\[...\]` in QMD source.
- Korean cross-references, where needed: `[-@fig-xxx]`, `[-@tbl-xxx]`, `[-@eq-xxx]`.
- Figure files: `Fig01.png`, `Fig02.png`, etc., in the same article directory.
- Figure captions should explain what the reader should observe and why it matters mechanically.

For Z Diagram articles, maintain `F ↔ σ ↔ ε ↔ u` and explain equilibrium, constitutive response, compatibility, work, and energy conjugacy. Do not introduce “Path I / Path II.”

### 4.5 Bilingual navigation and SEO

Use the established `language-switch` div with a link to the counterpart QMD. Korean series links should target Korean QMD files, not English directory URLs. Every bilingual article must be checked for working **English ↔ Korean** links/buttons. A page existing in both languages is not enough if readers cannot switch between them.

Select keywords independently for each audience:

- English: expressions researchers and engineers actually search for.
- Korean: expressions Korean engineers and students actually search for.

Do **not** generate Korean SEO keywords by simply translating the English list. Titles, descriptions, and categories should also be meaningful in their respective languages.

---

## 5. Article creation checklist

Before publishing a new bilingual article, verify:

- [ ] The English article explains a specific engineering question.
- [ ] The Korean article preserves the verified technical argument without literal translation.
- [ ] Both pages have the correct title, date, author, categories, and description.
- [ ] Korean author is `지광습`.
- [ ] Category strings match the corresponding homepage filters.
- [ ] English and Korean SEO keywords are selected independently.
- [ ] Equations use Quarto-compatible `$...$` and `$$...$$`.
- [ ] Figures exist, load correctly, and advance the engineering argument.
- [ ] References and numerical claims are traceable to sources.
- [ ] Bilingual buttons/links work in both directions.
- [ ] New article appears in the intended homepage listing and in the correct order.
- [ ] No unrelated homepage, navigation, or taxonomy changes have slipped in.

---

## 6. Render-and-verify workflow

Run commands from the project root in **Windows CMD**:

```bat
cd /d D:\Dropbox\Zi\semlab\Zi-SEM.github.io
```

### 6.1 Render the two homepages

```bat
quarto render index.qmd --to html
quarto render index-ko.qmd --to html
```

Check the console for warnings, particularly:

- `Div ... unclosed`
- Unexpected literal `:::`
- Missing or unrecognized cross-references
- Missing files, broken figure paths, or malformed YAML

**Zero warnings is necessary but not sufficient.** Inspect the generated HTML and, ideally, the page in a browser.

### 6.2 Inspect the Korean homepage HTML structurally

Use this Windows CMD one-liner:

```bat
powershell -NoProfile -Command "$s=[System.IO.File]::ReadAllText('_site\index-ko.html'); Write-Host ('Literal div markers: '+([regex]::Matches($s,'<p>:::</p>')).Count); Write-Host ('Listing containers: '+([regex]::Matches($s,'quarto-listing-container')).Count); Write-Host ('Listing items: '+([regex]::Matches($s,'class='+[char]34+'quarto-post')).Count)"
```

For the validated October 2026 state, the result was:

```text
Literal div markers: 0
Listing containers: 5
Listing items: 9
```

The number of listing items will change as new articles are published. **Do not treat 9 as a permanent requirement.** The five listing containers should remain unless the site's architecture is deliberately revised. Also verify that cards are not nested incorrectly and that the five sections show the expected articles.

### 6.3 Visual inspection

Open the local preview:

```bat
quarto preview
```

Check both languages for:

1. Five listing sections, with expected cards and correct order.
2. No visible `:::` or strangely formatted dates.
3. Correct spacing between Explore links.
4. Working English/Korean language switches.
5. Readable cards on desktop and mobile.
6. No missing figures or broken article links.

---

## 7. If the listing error returns: diagnosis without collateral damage

**Do not immediately rewrite the homepage.** Use a controlled test file and change one variable at a time.

1. Record Quarto version with `quarto --version` and save the warning output.
2. Check whether the problem is present in `index-ko.qmd`, `index.qmd`, or both.
3. Inspect `listing:` definitions, category filters, and insertion IDs.
4. Compare the failing page with the last known-good version.
5. In a temporary copy, remove only the displayed `date` field while preserving sorting.
6. Render the temporary file and count literal div markers in its generated HTML.
7. If necessary, reduce the number of listing definitions **in the test copy only** to isolate interactions.
8. Restore/keep all valid div opening and closing fences in every test.
9. Apply the smallest validated fix to the actual source.
10. Re-render and inspect the real homepage, not just the temporary copy.

The key diagnostic distinction is:

- **Source syntax problem:** malformed YAML, missing `:::`, or mismatched IDs.
- **Listing generation/rendering problem:** source appears well formed, but generated listing Markdown/HTML is malformed.
- **Content problem:** a particular article's metadata or field content triggers a template issue.

The October 2026 evidence supports a listing-field/rendering interaction, but future errors may have different causes. Avoid assuming the same diagnosis without testing.

**Never use a test that removes only `::: {#id}` while leaving its closing `:::`**, or vice versa. Such a test introduces a new syntax error and cannot reliably isolate the original problem.

---

## 8. Git safety and publishing

Before any publication:

```bat
git status --short
git diff --check
git diff -- index-ko.qmd
```

The October 2026 working tree also contained unrelated modified/untracked material (including Z Diagram drafts, category migration notes, and cartoon files). Preserve those files unless explicitly instructed otherwise.

**Never use `git add .` for a targeted homepage fix.** Stage only the intended files:

```bat
git add -- index-ko.qmd
```

Then inspect exactly what is staged:

```bat
git diff --cached --name-only
git diff --cached --check
```

Only when the staged list contains **exactly the intended files**:

```bat
git commit -m "Fix Korean homepage listing rendering" && git push
```

**Important:** `git commit` includes *all* staged changes, not merely the file most recently passed to `git add`. If other files are staged, review and resolve that situation before committing.

Do not assume temporary diagnostic files are disposable just because of their names; verify their contents or confirm they were created for this investigation before deleting them. Do not delete unrelated untracked files.

After publishing, verify both public homepages:

- https://zi-sem.github.io/
- https://zi-sem.github.io/index-ko.html

Check the relevant article pages and bilingual links as well.

---

## 9. Safe change-management principles

1. **One change, one hypothesis.** Avoid mixing category migration, styling, bilingual buttons, and listing fixes in a single diagnostic edit.
2. **Test in a copy first.** Preserve the original file until the proposed fix passes.
3. **Use the smallest effective fix.** The Korean date-display exclusion was preferable to restructuring all five listings.
4. **Preserve working asymmetry.** English and Korean pages need not have identical configuration when one side is stable and the other needs a documented workaround.
5. **Verify generated HTML.** A completed render can still produce structurally broken pages.
6. **Protect unrelated Git work.** Never stage everything to publish one page.
7. **Document known-good conditions.** Record Quarto version, commands, warning counts, and visual results when changing templates or listing settings.
8. **Treat upgrades as regressions to test.** After upgrading Quarto, rerender both homepages and inspect cards before removing the Korean workaround.

---

## 10. Minimal release gate

A Zi-SEM article or homepage change is ready to publish only when:

**Technical content is verified → both language pages render cleanly → listings and bilingual navigation work → generated HTML is structurally sane → Git staged files are scoped → publish → check the live site.**

**Core principle:** *Do not merely ask whether Quarto produced an HTML file. Ask whether the resulting page communicates the intended engineering content correctly and reliably.*


## 11. November 2026 source audit rules

- Use the exact canonical language-specific category for each homepage listing. Preserve additional topic tags and intentional cross-listing. Legacy ocean engineering includes wave energy; do not equate wave energy with offshore wind.
- Korean research-area pages should use a single category-driven listing with explicit fields excluding `date`, rather than incomplete manually maintained links. Check these pages after rendering.
- Verify reciprocal language links, local assets, cross-references, article descriptions, and publication dates. Dates need not match when translations are published separately; confirm intentional differences.
- A technically precise title must include material or model assumptions where essential (e.g. isotropic linear elasticity).
- Distinguish published evidence, interpretation, and unresolved verification, especially for conference materials; do not silently upgrade preliminary figures to verified findings.
- For article series, link to the overview and appropriate neighboring articles in the same language.
- Preserve drafts and unrelated Git changes. Draft QMD files can be rendered by broad project globs; review their status before publication.
- A source-only audit does not certify Quarto rendering. Use the actual local Quarto version and check the rebuilt homepages, research lists, metadata, and mobile layout.


## Default article listing style and bilingual landing-page parity (2026-11-27)

The existing English and Korean homepage article rows are the visual reference for every article listing. Use Quarto `type: default`, not `type: table`, manual title-only links, or grid cards. Each row displays the title, subtitle and a concise description, author, and a small thumbnail when a suitable actual figure exists. Keep English dates as before. For Korean listings explicitly specify `fields: [image, title, subtitle, description, author]` and retain `sort: "date desc"`; never reintroduce displayed dates without a controlled regression test. Do not invent a thumbnail for an article without figures. Prefer an explicitly selected representative figure already used in the article; retain existing image selections and language-specific figures.

Apply this style to the research overview, research-area pages, mechanics, perspectives, cartoon logs, beyond engineering, and legacy series pages. Use language-specific contents globs and category filters. Prefer automatic listings to manually maintained article lists. Preserve existing homepage layout and established taxonomy.

Bilingual landing pages must offer equivalent substantive introductions, section structure, navigation links, and article membership. A Korean landing page must not be reduced to a summary or a set of links when its English counterpart contains article lists and explanatory text. Write the Korean text naturally, not as literal translation; preserve the engineering scope and reasoning. If the Korean original contains useful additional explanations, consider preserving those in the English counterpart too. Check both languages side by side after rendering, including thumbnails and responsive layout.

## 12. Master contents index and internal editorial records (2026-11-27)

- Public master listings: `contents.qmd` and `contents-ko.qmd`, linked from their respective homepages. These supplement the existing research and topic listings; they do not change the taxonomy.
- Use separate language-specific globs for primary articles in `posts/*/index.qmd` and `posts/*/index-ko.qmd` and cartoons in `cartoon-log/*/index.qmd` and `cartoon-log/*/index-ko.qmd`. Keep alternate draft filenames out of the master listings. Mark any future unpublished primary source as `draft: true` and verify its exclusion in the production render.
- Use the established default article row, existing thumbnails, latest-first sorting, search and category controls. For the Korean index retain the explicit fields without the displayed date. Verify sorting and filtering, pagination, reciprocal language links, and both homepages in a local production render before committing. Do not remove the Korean date workaround to enable sorting.
- Maintain `Zi-SEM_Content_Inventory.md` as an internal source-based snapshot with actual bilingual titles, dates, URLs, categories, and related links. Record YouTube status only when verified. Refresh after publishing or metadata changes; the public listing itself updates automatically at render time.
- Maintain `Zi-SEM_Content_Roadmap.md` as a separate internal planning file. Proposed topics are not claims of completed research or scheduled publication. Update the roadmap when priorities change and link completed work to the inventory. Keep these internal files outside the public repository unless deliberate publication is approved.

## 13. New article package installation and path preflight (2026-11-27)

The first attempt to stage the vibe-coding article failed with `warning: could not open directory ... No such file or directory` and `fatal: pathspec ... did not match any files`. This establishes that Git could not find the intended path in the working tree at that moment; it does not establish why the package was missing or whether a later installation succeeded.

For a new bilingual article delivered as a ZIP:

1. Verify the archive contents before delivery. Use repository-relative paths `posts/<slug>/index.qmd` and `posts/<slug>/index-ko.qmd`, with any actual figures alongside them. Avoid an extra outer wrapper directory.
2. Explicitly tell the author where to extract the ZIP: the repository root when the ZIP already contains `posts/`. Do not extract such a ZIP into the `posts` directory itself. Do not overwrite an existing article or unrelated files without checking.
3. Before previewing or staging, confirm the current repository and both source files exist. Example for the vibe-coding package (Windows CMD):

```bat
cd /d D:\Dropbox\Zi\semlab\Zi-SEM.github.io
git rev-parse --show-toplevel
dir posts\vibe-coding-and-engineering\index.qmd
dir posts\vibe-coding-and-engineering\index-ko.qmd
```

If either file is missing, stop and check the extraction location. `dir /s /b *vibe-coding*` from the repository root can help locate a misplaced folder. Do not use `git add .` to work around a missing path.

4. Preview and complete the existing release gate. Then inspect `git status --short` and stage only the actual article sources and intended assets. Inspect the complete staged file list before committing.

```bat
git add -- posts/vibe-coding-and-engineering/index.qmd posts/vibe-coding-and-engineering/index-ko.qmd
git diff --cached --name-only
git diff --cached --check
```

Only when the staged set is correct, commit and push; check both live pages and language-specific listings. This example contains no figure assets; for other articles explicitly include the intended assets.

5. Distinguish **package prepared**, **installed locally**, **preview verified**, **committed/pushed**, and **live publication verified**. Record prepared articles separately in the internal inventory, with source metadata and expected URLs clearly marked as pending. Update the confirmed source baseline, counts and roadmap status only when corresponding evidence is available. A metadata date, a generated ZIP, a suggested publish command or an inaccessible public URL does not prove publication.

## Consistent bilingual switches and discoverability

- Use the same two-label language switch on every bilingual page, with the active language in bold and the other linked. Use the existing `language-switch` class. For English article pages: `<div class="language-switch">**English** | [한글](index-ko.qmd)</div>`. For Korean article pages: `<div class="language-switch">[English](index.qmd) | **한글**</div>`. Adjust relative targets for navigation pages.
- Do not replace a rich `keywords` list with the two or three main site categories. Preserve existing relevant keywords when editing an article. Select English and Korean search expressions independently, generally 12–20 meaningful terms for a technical article where justified; do not pad with irrelevant synonyms.
- Keep established listing categories exactly as required by the site. Add a small number of meaningful topic categories when appropriate for visible Quarto topic badges and navigation; retain the richer `keywords` metadata separately.
- Make the title, description, headings and article text accurately reflect the search intent. Metadata alone cannot guarantee search or AI visibility. Google Search does not use the meta-keywords tag for ranking or indexing.
- Check the rendered language switch, category badges, keyword metadata and article listing membership before publishing. Avoid global replacements, and preserve the Korean listing date-display workaround.
