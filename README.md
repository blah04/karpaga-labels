# Sri Karpaga Vinayagar Labels: website (v7)

A plain static website with 19 pages. It has no build step, framework or database, so you can upload this folder to any static host as it is.

The layout follows saiimpression.com, kept white with the brand orange:

- a dark top bar with phone, WhatsApp and email
- a sticky main bar with Labels, Industries and Company menus that open as large panels on hover or click, a "Printers & ribbons" pill, the call number and "Get a quote"
- on phones, a slide-in menu with search and fold-out sections, and a fixed bottom bar (WhatsApp, Get a quote, Call)
- the home page in the same order: hero, industry cards, product cards, all ranges, press pictures with the proof steps, printer banner, common faults, FAQ, quote form with map
- a dark footer with an orange quote card and four link columns

The type is Comic Sans MS, with the free Comic Neue font (in `assets/fonts/`) used on phones and computers that do not have Comic Sans.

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
| Barcode printers, scanners & ribbons | printers-ribbons.html |
| Artwork guide & FAQs | resources.html |
| Contact (quote form to WhatsApp or email, map) | contact.html |
| Page not found | 404.html |

Other files:

```
assets/site.css, assets/site.js   shared styles and behaviour
assets/logo.png, assets/mark.png  logo and favicon
assets/og-image.jpg               preview image for WhatsApp and social links
assets/labels/                    product images (each in 1600 px and 800 px)
assets/menu/                      small pictures for the menu panels
assets/fonts/                     Comic Neue (free font, licence in OFL.txt)
robots.txt, sitemap.xml           for Google
_source/                          the page copy (content.py), generator (build.py), styles and script; not needed on the host
```

## Product images

Every image was made with Kling AI from the company's own label photos, in the style of the owner's example shot (label rolls on a plain light-grey backdrop), plus press, finishing and industry scenes. Some pictures show brand labels the company prints. Those brands are never named in the text or image descriptions, and the site never calls them clients. Each picture was checked up close; any with mismatched, warped or misplaced labels was redone or fixed by hand. The footer says "Product images are based on our own labels".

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
