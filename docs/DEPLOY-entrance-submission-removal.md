# Deploy note — entrance-submission removal

**For:** Mark
**From:** Stephen (site rebuild)
**Context:** The entrance-submission content now lives on UL's own site, so it has
been removed from software-engineering.ie. The code changes are already on `main`
and in the exported Elementor templates. Two steps have to be done **by hand on the
live server** because a redeploy will not do them for you.

---

## What changed in the repo (already done)

- The `/entrance-submission/` page is deleted (builder, SQLite page, export template,
  manifest entry).
- Course page: the CAO-points card now points to UL for current points/requirements,
  and the "Entrance submission and routes in" section + button are gone. The genuinely
  useful cards from that section (Special Maths Exam, Mature students, International
  applicants) were kept, moved under a new "Other routes in" heading.
- All internal links to the page are removed (footer, schools-page button), so nothing
  on the site 404s.
- The deploy script's redirect block (`scripts/build_test_site.sh`) now 301-redirects
  **both** the old slug and the retired page to UL.

---

## Step 1 — Remove the live WordPress page

The page still exists in the production database until it is removed there.

1. WordPress admin → **Pages**.
2. Find **Entrance submission** (slug `entrance-submission`).
3. Move it to Trash (or set to Draft if you want to keep the content around).

Do the same for any older **about-the-ise-entrance-submission** page if one still exists.

## Step 2 — Update the `.htaccess` redirect block by hand

The deploy script only writes the redirect block **when `.htaccess` has none**. If the
live `.htaccess` already contains a `# BEGIN custom redirects` block (it does — it was
added in an earlier deploy), the script leaves it untouched, so you must update it
yourself.

Open the site's `.htaccess` at the web root and make the custom-redirects block read
exactly:

```apache
# BEGIN custom redirects
RedirectMatch 301 ^/about-the-ise-entrance-submission/?$ https://www.ul.ie/study/undergraduate/immersive-software-engineering-bsc-or-msc
RedirectMatch 301 ^/entrance-submission/?$ https://www.ul.ie/study/undergraduate/immersive-software-engineering-bsc-or-msc
# END custom redirects
```

(The first line may already be present from before; add the second `entrance-submission`
line if it is missing, and point both at the UL course URL above.)

---

## Verify after both steps

- Visit `https://software-engineering.ie/entrance-submission/` → should **301 to UL**,
  not show a WordPress page or a 404.
- Visit `https://software-engineering.ie/about-the-ise-entrance-submission/` → same.
- Spot-check that the **Course** page shows "Other routes in" and the CAO-points card
  referring to UL, and that the footer "Schools" link works.

Shout if anything redirects to the wrong place and I'll adjust the targets.
