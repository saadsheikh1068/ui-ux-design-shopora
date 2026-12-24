# Shopora — Design Handoff

**Sample / Concept Project by Saad Solutions** · Guru service: *UI UX Design for
Websites & Mobile Apps*

Shopora is a fictional fashion e-commerce brand created as a design sample.
All products, prices, ratings and orders are demo data. Visuals are original
CSS/SVG-style shapes and gradients — no stock photography or third-party logos.

> **Honest delivery note:** this concept is delivered as an interactive HTML
> prototype (`prototype/`) plus exported screen boards (`images/`). No editable
> Figma file exists for this sample; an editable Figma file can be produced on
> request for a real project.

## 1. Screens

| # | Screen | Purpose | Key elements |
| --- | --- | --- | --- |
| 01 | Mobile Home | Discovery | Greeting, search, category chips, seasonal hero, trending grid, tab bar |
| 02 | Mobile Product Listing | Browse & filter | Result count, size/price filter chips, 2-column product cards, add-to-bag |
| 03 | Mobile Product Detail | Decide | Gallery with dots, price + was-price, rating, size chips, colour swatches, save / add-to-bag |
| 04 | Mobile Cart / Checkout | Convert | Step indicator (Bag–Delivery–Pay), quantity steppers, promo field, totals, primary CTA |
| 05 | Mobile Profile | Account | Member header, stats, order status cards, account menu, tab bar |
| 06 | Web Homepage | Storefront | Top nav, hero with product card, trust row, trending grid |

## 2. Components

- **Buttons:** primary (plum fill, white text), secondary (white, bordered),
  small (card actions), full-width (checkout). Radius 14px, min height 44px.
- **Chips:** filter/size selectors; selected state = ink fill, white text.
- **Inputs:** search field, promo-code field; radius 12–14px, 1px border
  `#EADFD8`, visible label or placeholder with `aria-label`.
- **Product card:** image area (gradient + garment silhouette in this concept;
  real photography in production), name, rating, price + optional was-price.
- **Order card / status tag:** order number, delivery summary, pill status tag.
- **Tab bar (mobile):** Home, Shop, Saved, Profile with active-state dot + label.
- **Swatches:** 34–40px circles, selected state = 3px plum ring.

## 3. Design tokens

### Colours
| Token | Hex | Use |
| --- | --- | --- |
| Plum Primary | `#6D1F3C` | Primary actions, headlines accents |
| Plum Light | `#8A2A4E` | Gradients, hover states |
| Gold Accent | `#C9A227` | Logo dot, highlights, focus ring |
| Ink | `#22162B` | Body text, selected chips |
| Ivory Background | `#FBF7F2` | Screen background |
| Blush | `#F3E2D8` | Image/hero backgrounds |
| Sage | `#9DB29A` | Secondary product imagery |
| Muted Text | `#7A6E7E` | Captions, secondary text |
| Border | `#EADFD8` | Card/input borders |
| Saad Solutions Navy (cover only) | `#0B1F3A` | Portfolio cover branding |

### Typography
- Display: serif (Georgia / Playfair-style), 34–58px, tight leading — headlines
- Heading: sans-serif bold, 20–28px
- Body: sans-serif, 16–17px, 1.5 line height
- Caption: sans-serif, 13–14px, muted colour

### Spacing & shape
- 4pt spacing scale: 4 / 8 / 12 / 16 / 24 / 32 / 48
- Screen padding: 18px mobile, 36–48px web
- Radius: inputs 12, buttons 14, cards 16–18, hero 22–28, phone frame 42
- Elevation: soft shadows only on floating cards; flat bordered cards elsewhere

## 4. Responsive behaviour

- **Mobile (≤820px):** single column, 2-column product grid, bottom tab bar,
  hero stacks above content, tap targets ≥44px.
- **Web (>820px):** two-column hero, 4-column product grid, top navigation.
- Product grids use fluid columns; images keep a fixed aspect ratio so cards
  never jump while loading.
- Type scales down one step on small screens; no horizontal scrolling.

## 5. Interaction notes

- Category/size chips: single-select within their group, instant visual state.
- Add to bag: button confirms ("✓ Added") and a live-region toast announces it.
- Quantity steppers: clamped 1–9; totals update in a real build.
- Checkout: step indicator shows progress; promo field never blocks checkout.
- Guest checkout is allowed by design; account creation is offered after order.
- Prototype interactions are front-end only — no real cart, payment or data.

## 6. Accessibility notes

- Plum `#6D1F3C` on ivory and white on plum meet WCAG AA contrast for UI/large
  text; muted text is used only for secondary information.
- Focus-visible outline (gold, 3px) on all interactive elements.
- Icon-only controls carry `aria-label`s; status messages use `aria-live`.
- Selected states are never colour-only (fill + label weight/dot also change).
- Minimum tap target 44×44px; body text ≥16px on mobile.

## 7. Developer handoff notes

- Tokens above map 1:1 to CSS custom properties (see `prototype/style.css`
  `:root`) — reuse the same names in the production design system.
- Build components in this order: tokens → buttons/chips/inputs → product card
  → tab bar/nav → screens.
- Replace concept gradient imagery with real product photography at the same
  aspect ratios (card ≈ 4:3, detail gallery ≈ 1:1, hero ≈ 4:3).
- States still to design for production: empty cart, out-of-stock size, form
  errors, loading skeletons, order-tracking detail.
- Prices shown are demo values; format currency per locale in production.

## 8. User flow summary

Shopping: **Browse → Product → Cart → Checkout → Confirmation**
Account: **Sign in → Profile → Orders / Wishlist / Settings**
(see `images/user-flow.png`)
