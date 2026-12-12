# PAC / PLASTBAU Arabia: Website & TDS Audit, Prioritized Fix List

**Date:** 12 December 2026
**Scope:** plastbauarabia.com (English and Arabic home, About, Contracting, FAQ, Contact, E-Wall and E-Deck product pages, the two web TDS pages, Resources: TDS, Method Statements, Drawings, Certificates), the downloadable E-Wall, E-Deck and White EPS PDFs, and a web search for the old "PSC" name.
**Not yet covered:** brochures, company profile, posters, videos, prequalification documents and any internal files. Upload those and they will be audited against this same list.

---

## Summary

1. **The website is mostly clean of the old "PSC" name.** PSC still appears in **LinkedIn job posts** ("Plastbau Specialized Contracting (PSC)", "disclosed to shortlisted candidates by PSC") and in **Google's cached snippet** of an old project URL.
2. **E-Wall and E-Deck TDS are not missing, but they are not fit for purpose.** Each system has three versions (product page, web TDS page, downloadable PDF). The numbers in them **do not agree**. The PDFs are unbranded PowerPoint exports from an old MOH tender, with typos and a copy-paste error.
3. **The biggest commercial risk is conflicting technical numbers** (E-Deck U-value 0.21 vs 0.26, E-Deck depth 13–27 vs 18–32 cm, E-Wall EPS thicknesses). A consultant who compares two pages will question all of the data.
4. **Who did the work is not clear.** Project pages say "PLASTBAU Arabia supplied and installed…". The Contracting page says the same projects show "PAC's construction capabilities".

---

## P1: Fix now (credibility or compliance risk)

| # | Issue | Where | Fix |
| --- | --- | --- | --- |
| 1.1 | **E-Deck U-value conflict.** Product page: "Reference U-Value 0.21 W/m²K" with no build-up given. Web TDS and PDF: **0.26 W/m²K** for a 240 mm element, 80 mm concrete and finishes (≈368 mm). | `/product/icf-system-for-roofs/` vs `/products/e-deck/technical-data-sheet/` and `e-deck-data-sheet-pdf.pdf` | Use one value, tied to a stated reference assembly. If 0.21 comes from a newer calculation, publish that build-up and the calculation basis, and retire 0.26. Otherwise change the product page to 0.26. |
| 1.2 | **E-Deck depth conflict.** Product page: overall depth **13–27 cm** (custom up to 50), flange 3–8, rib 10–28. TDS and PDF: element height **18–32 cm**. | Same as above | Have the technical team confirm the current mould range and use one table on every surface. |
| 1.3 | **E-Wall EPS thickness conflict.** Product page: internal **5–10 cm**, external **5–25 cm**. Web TDS and PDF: internal **50–150 mm**, external **50–150 mm**. | `/product/icf-system-for-walls/` vs `/products/e-wall/technical-data-sheet/` and `e-wall-data-sheet-pdf.pdf` | Confirm the real ranges and use them everywhere. |
| 1.4 | **E-Wall system description conflict.** Product page: two EPS panels "connected by pre-mounted vertical steel reinforcement", elements up to 120 × 500 cm. TDS: "double-layer Ø8–16 mm vertical + horizontal steel", concrete core 100–300 mm, with no element size. The two read like different products. | Same as above | Write one system definition: panel make-up, connector or pre-mounted steel, core range, element size. Put it in both places. |
| 1.5 | **Downloadable E-Wall and E-Deck PDFs are legacy files.** The PDF metadata shows *"Microsoft PowerPoint – MOH E-Wall Data Sheet"* and *"…E-Deck General Data Sheet"*. They carry the header "PLASTBAU ARABIA COMPANY LTD." but no logo system, document number, revision, date or contact block. | Resources → TDS and Method Statements | Replace them with controlled TDS PDFs (see P1.7). |
| 1.6 | **Errors inside the PDFs.** E-Deck "Advantages" says *"Fully thermal insulated load bearing **wall**"* (copied from E-Wall). Typos: "Tow sheets", "expandable polystyrene" (should be *expanded*), "embeded withen", "stringh", "per-engineered", "Galvanize Steel". The E-Deck drawing shows a "6 cm" topping while the thermal example uses 80 mm. | `e-deck-data-sheet-pdf.pdf`, `e-wall-data-sheet-pdf.pdf` | Remove them with the re-issue. Until then, unpublish the PDFs and link the web TDS pages, which are cleaner. |
| 1.7 | **No controlled TDS exists for E-Wall or E-Deck.** The web TDS pages are HTML only: no PDF download, no revision or date. They say "as issued by the PLASTBAU Arabia technical team" with no sign-off. | `/products/e-wall/…`, `/products/e-deck/…` | Issue **TDS-EW-01 Rev 0** and **TDS-ED-01 Rev 0** as branded PDFs with doc no., revision, date, approver and disclaimer. Content to cover: EPS grade, density and λ; fire classification of the EPS (FR grade, ASTM E84 or equivalent); steel grade and galvanizing; dimensional table; reference U-values with build-ups; span or load guidance or "by design" note; SBC 601/602 energy compliance statement; handling and storage. Link the same PDF from the product page, the TDS page, the Resources page and the FAQ. |
| 1.8 | **"PSC" still public on LinkedIn.** Company-page and job posts say "Plastbau Specialized Contracting (PSC)" and "disclosed to shortlisted candidates by PSC". | LinkedIn company page and the Project Manager job post | Edit live posts to "PLASTBAU Arabia Contracting (PAC)". Repost any open roles. Update the About section of the LinkedIn page. |
| 1.9 | **E-Deck λ / density mismatch (please check).** The product page says EPS density 25 kg/m³. The PDF thermal calculation uses a ceiling element at **λ = 0.030 W/mK**. That is a Grey/Graphite EPS value: your own White EPS TDS gives ≈0.035–0.036 at 22–25 kg/m³. | E-Deck PDF vs White EPS TDS | State the EPS grade (white or graphite) in the E-Deck TDS. If the U-value assumes graphite but white is supplied, the U-value is overstated. |

## P2: Fix this month (brand consistency and clarity)

| # | Issue | Where | Fix |
| --- | --- | --- | --- |
| 2.1 | **Who did the work is unclear.** Every project card says "PLASTBAU Arabia supplied and installed…", and the project template field is "PLASTBAU Scope: Supply & Installation". The About page says PAC does installation, and the Contracting page says the portfolio shows "PAC's construction capabilities". | Project pages, Contracting, About | Use "Supplied by PLASTBAU Arabia · Installed by PAC" (or the true split) on each project. Add a "Contractor: PAC" field. |
| 2.2 | **Mixed positioning of PAC.** Homepage (EN and AR): "Supply and installation by one accountable team". Contracting and FAQ: PAC is an "independent contracting business… using different suppliers". | Home vs Contracting/FAQ | Agree one line, for example *"PAC: independent contractor, with direct access to PLASTBAU manufacturing."* Use it on the home, About and Contracting pages. |
| 2.3 | **Legal name written five ways:** "PLASTBAU Arabia Co. Ltd." (site footer), "PLASTBAU ARABIA COMPANY LTD." (PDFs), "Plastbau Arabia Co. LTD" (LinkedIn), "Plastbau Arabia Ltd. Co" (old page title in Google), plus the LinkedIn slug "plastbau-arabia-limited". | Site footer, PDFs, LinkedIn | Choose the CR-registered form and use it in every legal line. Use **PLASTBAU Arabia** as the trading name and **PLASTBAU Arabia Contracting (PAC)** for the contracting arm. |
| 2.4 | **Product names vary:** "E-Wall/E-Deck" on the site, "eWall/eDeck" and "Plastbau eDeck" in the PDF graphics. "Grey EPS (Graphite EPS)" is shown, but URLs and filenames use "silver". FAQ uses "PlastRoof/PlastWall" for Composite Panel. | PDFs, URLs, FAQ | Lock names in a naming sheet: **E-Wall, E-Deck, Grey EPS**. Keep old URLs as 301 redirects. |
| 2.5 | **E-Deck scope conflict.** The product page covers *floors and roofs*. The TDS is titled *"Insulated One-Way Ribbed **Roof** Slab System"* and lists roof uses only. The URL is `icf-system-for-roofs`. | E-Deck pages | Retitle the TDS "…Floor and Roof Slab System" if floors are supported. |
| 2.6 | **Mislabelled resources.** The Method Statements page lists the E-Wall and E-Deck *data sheets* under "Available now", but they are not method statements. The E-Wall and E-Deck method statements are "on request" only. | `/resources/method-statements/` | Publish generic E-Wall and E-Deck installation method statements (MS-EW-01, MS-ED-01). Remove the data sheets from this page. |
| 2.7 | **Old URL with stale Google snippet that shows "PSC".** `/house-facade-with-simple-ornaments-project/` now shows "Contemporary Arabic-Style Villa", but Google still shows "The key to PSC successful work output…". | Search Console | Move to `/projects/contemporary-arabic-style-villa/` with a 301. Request reindexing in Search Console. Check other legacy slugs for the same problem. |
| 2.8 | **XPS is listed as a product but is not available.** The FAQ says XPS specs are "planned… final availability should be confirmed". | `/products/xps/`, `/products/xps-panels/`, FAQ | Label it "Coming soon" or hide it until stock and a TDS exist. |
| 2.9 | **E-Wall tolerance "+4 mm/m"** is one-sided and unclear. | E-Wall product page | Write it as "± x mm" with the test basis. |

## P3: Housekeeping

| # | Issue | Fix |
| --- | --- | --- |
| 3.1 | All downloadable PDFs are served from the **old theme folder** (`/wp-content/themes/plastbau/assets/docs/`), while the live theme is `plastbau-black`. A theme cleanup would break every TDS link. | Move documents to `/wp-content/uploads/docs/` (or a media library) and redirect. |
| 3.2 | PDF titles are internal names ("Copy of Copy of White EPS Data Sheet"). | Set proper document titles and metadata on re-issue. |
| 3.3 | The TDS library has **no TDS for EIFS, Coated EPS (MSDS only), Composite Panel, Hourdi blocks, Block inserts, Overlap panels or EPS beads**. | Add these to the TDS backlog after E-Wall and E-Deck. |
| 3.4 | The Certificates page lists no certificates at all (request-only). | Publish at least the SASO / ASTM C578 conformity, the ISO certificates if held, and the Civil Defense fire approval for FR EPS if held. These help win prequalification. |
| 3.5 | An old Aramco supplier listing shows phone 013 893 4545. The site shows +966 13 812 1862. | Update the vendor registrations (Aramco, SABIC, Etimad) with the current contacts and the PAC name. |
| 3.6 | The Contracting page loads its logo from the old theme (`plastbau/…/logo-contracting.svg`). | Move it to the current brand assets. |

---

## E-Wall / E-Deck: proposed single source of truth (for technical team to confirm)

| Item | E-Wall: values found | E-Deck: values found |
| --- | --- | --- |
| Overall depth / element height | Wall 200–600 mm (TDS); element height 40–500 cm (product page) | **13–27 cm (product page)** vs **18–32 cm (TDS/PDF)** |
| EPS thickness | Int **5–10 cm** / Ext **5–25 cm** (product page) vs **5–15 / 5–15 cm** (TDS/PDF) | Flange 3–8 cm (product page only) |
| Concrete | Core 100–300 mm (TDS only) | Topping "by design"; PDF drawing 6 cm, thermal example 80 mm |
| Steel | Pre-mounted vertical (product page) vs double-layer Ø8–16 V+H (TDS) | Galvanized Z-profiles; ribs at 600 mm c/c |
| EPS density / λ | 25 kg/m³ white (TDS thermal example) | 25 kg/m³ (product page); λ 0.030 used in calculation (PDF) |
| U-value | 0.29 W/m²K @ 50/130/50 mm + finishes (TDS only) | **0.21 (product page)** vs **0.26 (TDS/PDF)** |
| Element width | ≤120 cm (product page) | 60 cm |
| Fire classification | **Not stated anywhere** | **Not stated anywhere** |
| Span / load tables | n/a | "By design" only |

**Decision needed from the technical manager:** confirm the current value in each row that has two values. Those values then go into TDS-EW-01 and TDS-ED-01 Rev 0.

---

## Suggested order of work

1. The technical manager confirms the table above (≈1 day).
2. Issue branded TDS-EW-01 / TDS-ED-01 PDFs. Update the product pages, TDS pages and FAQ in the same release.
3. Unpublish the legacy PowerPoint PDFs and redirect their URLs to the new PDFs.
4. Clean up LinkedIn for PSC, fix project attribution, adopt the naming sheet.
5. Next: audit brochures, company profile, posters and videos once uploaded.
