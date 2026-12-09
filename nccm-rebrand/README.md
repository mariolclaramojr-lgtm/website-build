# New Creation In Christ Church — Hayford rebrand

Site: https://rrnewcicc.wpenginepowered.com (Themeco Pro / Cornerstone, Hayford template)
Content source: https://www.newcreationinchristministries.com (old Wix site) + client intake form.

## Brand
| Global Color | Before (Hayford blue) | After (NCCM red) |
|---|---|---|
| Accent / Link | rgb(59, 85, 230) | rgb(214, 36, 42) |
| Accent Dark / Link Interaction | rgb(43, 67, 196) | rgb(168, 24, 30) |
| Accent Light (on dark) | rgb(175, 189, 255) | rgb(255, 92, 92) |

Ink, paper, fonts unchanged. Global CSS reads the Global Colors, so no CSS edits were needed.

Logo lockups (this folder) are built from the client's NCCM badge + Manrope wordmark:
`nccm-logo-white.png` (media 695, dark headers + footer), `nccm-logo-dark.png` (694, sticky/solid headers),
`nccm-icon-512.png` (693, full badge), `nccm-favicon-512.png` (755, simplified mark used as Site Icon + Pro favicon/touch/tile icons).

## Changed on the site
- Headers 585, 586, 496 and footer 587: logo, alt text, footer copy, contact details, wordmark "NEW CREATION".
- Theme options: Facebook, Instagram, YouTube URLs; X cleared.
- Menus: Main / Mobile ("Connect" → "Ministries"), Footer Explore, Footer Join Us (real service times), get-connected.
- Pages: Home, About (purpose, 7 Essentials, Statement of Faith, Pastor Jay & Sister May Jones),
  Ministries (12 ministries, page 12 renamed), Give (Tithe.ly, Venmo, Cash App, Zelle), Plan Your Visit (FAQ),
  Watch Live (YouTube channel live embed), Get Connected, plus global address/phone/email swaps on every page.
- Components 591 (closing CTA), 592 (service times + contact + map), 631 (give online).
- 14 church photos uploaded (media 687–703) with corrected alt text.

Every page/layout/component write was backed up by CSMCP (`cs_list_backups` / `cs_restore_backup`).

## Round 2 — client photos & events (Dec 8)
- 20 client photos uploaded (media 758–777) and placed across Home (hero now a photo, not stock video), banners on
  About/Events/Plan Your Visit/Give/Sermons/Watch Live/Get Connected/Thank You, Ministries sections, closing CTA and
  Give Online components. Ministries › Evangelism button links to the YouTube Shorts (street outreach).
- Events: Sunday Service (Sun 11:30AM–2PM), Tuesday Bible Study (6:30–8:30PM), Friday Discipleship (7–8:30PM), weekly,
  location "New Creation In Christ Church" (mec_location 34). Demo events trashed.
- Removed the Hayford favicon override from global JS (x_custom_scripts) — it replaced the Site Icon in the browser.
- get-connected menu items: restored arrow icons (meta menu-item-anchor_graphic_icon = arrow-right).
- Not yet used: 7 Drive photos over 10 MB and the 199 MB "Only You Jesus (Prayer).mp4" (connector download limit).

## Round 3 — NCCC logo & congregation photo (Dec 9)
- Client sent the badge with "NCCC" (New Creation In Christ Church) replacing "NCCM". New files: `nccc-logo-white.png` (779),
  `nccc-logo-dark.png` (780), `nccc-icon-512.png` (781), `nccc-favicon-512.png` (782). Swapped in headers 585/586/496,
  footer 587, Site Icon, and Pro favicon/touch/tile options. The `nccm-*` files are kept for history only.
- Congregation photo (783, IMG_0791) replaces the stock Hayford welcome video on Plan Your Visit › "Welcome to church".
