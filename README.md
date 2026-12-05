# Sri Karpaga Vinayagar Labels: website (v10)

A plain static website with 20 pages. It has no build step, framework or database, so you can upload this folder to any static host as it is. The only live data is the ready stock list, which the page reads from a Google Sheet that staff update.

The layout follows saiimpression.com, kept white with the brand orange:

- a dark top bar with phone, WhatsApp and email
- a sticky main bar with Labels, Industries and Company menus that open as large panels on hover or click, a "Printers & ribbons" pill, the call number and "Get a quote"
- on phones, a slide-in menu with search and fold-out sections, and a fixed bottom bar (WhatsApp, Get a quote, Call)
- each label range page: a job docket, "Where these labels are used" (pick a use and see what the label goes through and the build we would start with, drawn as layers), "Options for this range" (pick the face stock, finish, shape, adhesive and format and see a picture of it), the kinds we print, the face stock table, common faults, the press steps and FAQ
- the home page: a hero with the words on the right and a video of the label press on the left, "What will your label go through?", industry pictures, labels we print, all ten ranges, a diagram of the press, the proof steps, the printer banner, common faults, FAQ, and the quote form with the map
- a dark footer with an orange quote card and four link columns

The titles (the large headings) use Archivo, a free font (licence in `assets/fonts/OFL.txt`) served from the site itself. Everything else stays in Comic Sans MS, with the free Comic Neue font (licence in `assets/fonts/OFL-comic-neue.txt`) used on phones and computers that do not have Comic Sans. In v9 the owner asked for a more professional look on the titles only.

No client logos or client names appear in the text.

## Pages

| Page | File |
|---|---|
| Home | index.html |
| Industries we print for | industries.html |
| About us | about.html |
| Why choose us | why-us.html |
| All label ranges, materials and finishes | products.html |
| Barcode & thermal labels | barcode-labels.html |
| Textile & garment labels | textile-labels.html |
| Jewellery tag labels | jewellery-labels.html |
| Pharma & healthcare labels | pharma-labels.html |
| Beauty & personal care labels | beauty-labels.html |
| Food, bakery & FMCG labels | food-labels.html |
| Industrial & automotive labels | industrial-labels.html |
| Hologram & security labels | security-labels.html |
| Foil, metallic & embossed labels | foil-embossed-labels.html |
| Plain, printed & A4 sheet labels | plain-printed-labels.html |
| Ready stock sizes (live from the stock sheet) | ready-stock.html |
| Barcode printers, scanners & ribbons | printers-ribbons.html |
| Artwork guide & FAQs | resources.html |
| Contact (quote form to WhatsApp or email, map) | contact.html |
| Page not found | 404.html |

## Look and movement (v10)

- Plain, consistent frames: photographs with the same rounded corners, ink headings, one orange, no sticker shapes, no tilting cards, no gold.
- The home hero plays a short, silent, looping video of the label web running through the press, behind a white fade so the words stay easy to read. A small button pauses it. It does not load for people who set "reduce motion" or "data saver", who see a still picture instead.
- "What will your label go through?" steps through four cases on its own and shows the face stock, adhesive and finish for each. It stops when someone points at it or picks a case.
- The range list drives a large picture with the range's spec beside it. On phones the list shows small pictures instead.
- A drawing of the press shows a roll being printed, foiled, die-cut and rewound. It runs only while it is on screen, and pointing at a step lights that station.
- On the range pages, "Where these labels are used" stacks the layers of the suggested label one by one when it comes into view. In "Options for this range" the picture changes as each option is picked. "Quote this build" and "Send on WhatsApp" carry the chosen build into the quote form or the WhatsApp message, so the customer does not have to type it again.
- The options and suggested builds come only from what each range already lists (face stocks, finishes, adhesives and formats). Nothing new is offered. Size is left for the customer to tell us.
- Inner pages: the photograph drifts slowly and the job docket rows settle in when the page opens. Sections below the fold fade up gently once.
- Everything works without the movement.

## Ready stock list (updated by staff)

The ready stock page reads this Google Sheet each time it opens:
https://docs.google.com/spreadsheets/d/1HH7yJ5TVw2F5rMbtMRLDDEv5MbvSG09yJPONN8w9ab4/edit

- Staff change only the **Stock** column (In stock, Low stock, Out of stock). The website shows the change the next time a customer opens or refreshes the page, usually within a minute or two.
- To add a size, add a row and fill **Size**, **Shown on website as**, **Group** and **Stock**, then tick **Show on website**. Untick it to hide a row without deleting it.
- Groups: Paper labels, Thermal labels, Colour stickers, Polyester labels, Jewellery tags, Tags, Ribbons and rolls. To hide all ribbons and rolls, untick those rows.
- The first column, "Item (as staff know it)", is never shown on the site. Rates and prices are not in the sheet and never shown.
- The sheet must stay shared as "Anyone with the link can view", or the page cannot read it. If it cannot, the page shows the saved list and asks customers to call.
- The tab "How to update" in the sheet repeats these steps for staff.
- The page shows the sizes as a list under each group. Each group has a picture (Tags has a drawing, as there is no photo of plain tags yet) and each row has a small drawing of that label at its real proportions, in its colour, on its liner. Ribbons and rolls show a roll.

Other files:

```
assets/site.css, assets/site.js   shared styles and behaviour
assets/logo.png, assets/mark.png  logo and favicon
assets/og-image.jpg               preview image for WhatsApp and social links
assets/labels/                    product images (each in 1600 px and 800 px)
assets/menu/                      small pictures for the menu panels
assets/fonts/                     Archivo for titles and Comic Neue (free fonts, licences in OFL.txt and OFL-comic-neue.txt)
assets/video/                     the press video (MP4, under 1 MB) and its still picture
assets/stock/                     the group pictures on the ready stock page (cut from the product images)
robots.txt, sitemap.xml           for Google
_source/                          the page copy (content.py), generator (build.py), styles, script and the saved stock list; not needed on the host
```

## Product images

The press video is a 5-second Kling AI clip made from the press picture, cut into a seamless 3-second loop so the label web runs on the left, beside the words. Every image was made with Kling AI from the company's own label photos, in the style of the owner's example shot (label rolls on a plain light-grey backdrop), plus press, finishing and industry scenes. Some pictures show brand labels the company prints. Those brands are never named in the text or image descriptions, and the site never calls them clients. Each picture was checked up close; any with mismatched, warped or misplaced labels was redone or fixed by hand. The footer says "Product images are based on our own labels".

When real photos of the press, the unit or finished jobs are available, they can replace any file in `assets/labels/` under the same name.

## Before launch

1. **Domain.** The site assumes `www.karpagalabels.in`. If you buy a different domain, replace that text in every .html file, robots.txt and sitemap.xml (a find-and-replace across the folder).
2. **Please confirm these statements** (change or remove any that are not true):
   - "You see and approve a proof before we print."
   - "We dispatch across Tamil Nadu and to other states."
   - "Short trial runs or large repeat orders."
   - "We keep your specifications on file so repeat orders match."
   - Contact name M.S. Rajan on the About and Contact pages.
3. **WhatsApp** goes to 94433 26264. If WhatsApp is on the other number, replace `919443326264` in the .html files and assets/site.js.

## Hosting (free) and the domain

We recommend **Cloudflare Pages** on the free plan: free SSL, fast in India, no bandwidth bill, and you upload the folder by drag-and-drop.

1. Buy the domain (GoDaddy or any registrar, 3 years). Skip their hosting, email and website-builder add-ons.
2. Make a free Cloudflare account. Go to **Workers & Pages → Create → Pages → Upload assets**, name the project and drag in this folder.
3. In Cloudflare, **Add a domain** (free plan). Cloudflare gives you two nameservers.
4. At GoDaddy, go to **My Products → your domain → DNS → Nameservers → Change**, then paste Cloudflare's two nameservers.
5. In the Pages project, go to **Custom domains → Set up a domain**. Add `yourdomain.in`, then `www.yourdomain.in`.

## After launch (for Google)

- Add the site in Google Search Console and submit `sitemap.xml`.
- Create a Google Business Profile ("label manufacturer Madurai") with the same name, address and phone as the site, and ask regular customers for reviews.
- List the company on IndiaMART and JustDial with the same details, and link the site from Instagram and WhatsApp Business.
