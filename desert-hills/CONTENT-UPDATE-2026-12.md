# Desert Hills Bible Church: content update round (Dec 2026)

Source: Daniel's tracked edits in the "Desert Hills Bible Church" Google Doc + Jay's brief email (Dec 8).
Staging: https://rrdeserthillsc.wpenginepowered.com/
Backups of every page tree taken before editing: `backups/*.full.json`; global CSS before: `backups/x_custom_styles.before.css`.

## Done
- **All pages:** ~40 text edits from the doc, including "Desert Hills Bible Church" in the key headings and labels.
- **Home**
  - The service bar now says "The 10:30 AM service streams on YouTube".
  - Groups step has two new links: home groups and Sunday morning equip groups.
  - Ministries grid trimmed to Kids, Students, Young Adults, Adults and Care & Counseling, with a "See All Ministries" button.
- **I'm New**
  - Groups FAQ updated.
  - New FAQ: "Can I attend a congregational prayer meeting?"
  - "Both services fill up fast".
- **About**
  - Leadership: Sarah Hubbard is now "Children's Ministry Director".
  - History is now five cards: 1969 · Greenway · COVID era · Glendale · Oasis. The closing quote is removed.
- **Ministries**
  - New sections: Young Professionals and Family Ministries, plus jump links.
  - Updated chips for Young Adults, Men, Women and Care.
  - All "Get Connected", "Contact Us", "Request Care" and "Get Involved" buttons go to the new **Get Connected** page, with the ministry pre-selected on the form.
- **New page: /get-connected/**
  - Uses Gravity Form #7 "Get Connected": name, email, phone, a ministry dropdown (pre-fillable by `?ministry=`) and a message.
  - Notifications go to the WP admin email. Submitting sends people to /thank-you/.
- **Kids:** volunteer FAQ ("after attending DHBC for at least six months"); Sarah Hubbard's title.
- **Students:** Wednesday chip changed to 6th–12th; Winter Retreat card removed; Fellowship Nights text updated.
- **Next Steps**
  - Equip table now has a Time column and all six classes.
  - Membership: about 4 times a year, "Meal included" removed, next class Sat Jan 23 at 8:00 AM.
  - Baptism: Jan 10.
  - Serve lists rebuilt: Ushers, Communion, Parking, Shuttle, Medical, Coffee, and "spring and fall" notes.
- **Bible Institute:** "Theology of the New Testament" course; "Taught by …" lines; "Biblical Hermeneutics" chip.
- **Give:** removed the "2,188 international sermon plays" stat.
- **Events:** calendar day hover fixed. It was a large blue circle with blue text; it's now a sand tile with a navy date. The rule is in global CSS.

## Not done / needs an answer (send to Daniel via Jay)
1. **Grade ranges disagree.** Daniel changed Students to 6–12 on the homepage, I'm New and Next Steps (and Kids to Birth–5th on I'm New). The Kids and Students pages and the Ministries page still say Birth–6th / 7th–12th. Which is right?
2. **Oasis numbers.** He changed the goal to $20,000,000 and the phase to "1". The page still says 15.9% funded, which matches the old $2M goal ($318,185 of $20M is 1.6%). I held this change; please confirm the goal, phase and percentage.
3. **Bible Institute.** The course was renamed "Theology of the New Testament", but its description still describes Hermeneutics. Is there a new description?
4. **Equip Groups.** The card still says "Sundays at 8:30 AM", but three classes are now at 10:30. Rooms for the Greek and "No One Like Him" classes are missing.
5. **Membership.** The "51 of 62 seats taken" bar is from the old class. Should it be updated or removed?
6. **About.** Supporting Staff and Ministry Coordinators groups need names (and photos). Bios are still needed. The "What We Teach" document needs to be attached.
7. **Planning Center links.** None are in the doc yet. Existing buttons point to the general churchcenter.com registrations and groups pages.
8. **MEC event-category pages return 404** (e.g. /category/men/). The category slug clashes with blog categories. Fix in wp-admin › MEC › Settings › Slugs (e.g. `events-category`); then point the "See What's Coming Up" buttons (YA, YP, Family) to their categories. Until then they go to /events/.
9. **Prayer meeting FAQ** is written as "first Sunday evening of each month at 6:00 PM, January through November". Please confirm "of each month".
10. **Daniel's open doc comments:** how the VBS info gets updated; why the blog sits under Events in the doc; "how does this look?" on Explore Home Groups.
11. **Get Connected form.** Who should receive the notifications? Currently the WP admin email.
