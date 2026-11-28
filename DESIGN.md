---
name: ASCEND
description: Shared visual rules for the ASCEND personal dashboard
colors:
  background: "#090e1a"
  background-raised: "#101829"
  text: "#f3f6ff"
  muted: "#9baac2"
  faint: "#6f7f99"
  accent: "#bfd6fa"
  success: "#9ee3c1"
  danger: "#f5aab3"
typography:
  page:
    fontFamily: "Inter, ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "clamp(34px, 4.2vw, 54px)"
    fontWeight: 800
    lineHeight: 1.08
    letterSpacing: "-0.03em"
  body:
    fontFamily: "Inter, ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.5
  control:
    fontFamily: "Inter, ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
    fontSize: "13px"
    fontWeight: 700
    lineHeight: 1.2
rounded:
  input: "12px"
  control: "12px"
  item: "14px"
  card: "20px"
  hero: "24px"
spacing:
  "1": "4px"
  "2": "8px"
  "3": "12px"
  "4": "16px"
  "5": "20px"
  "6": "24px"
  "8": "32px"
  "10": "40px"
---

# Design System: ASCEND

## Overview

ASCEND is a compact personal dashboard with a dark blue and violet glass surface, pale text, fine borders, soft depth, and restrained motion. The six pages retain their own task-specific layouts while sharing type, spacing, control, card, and responsive rules. `design-system.css` is the visual source of truth; the earlier inline CSS and `food.css` contain page-specific treatments and legacy rules.

## Colors

Use the existing `--bg`, `--bg-2`, `--text`, `--muted`, `--faint`, `--accent`, `--green`, `--red`, `--line`, `--line2`, and `--glass` variables in `index.html`. The status colors in Food remain semantic. Keep text readable on translucent surfaces and preserve the current cool palette; do not replace glass panels with flat generic cards.

## Typography

| Role | Size | Weight | Line height | Tracking |
| --- | --- | --- | --- | --- |
| Page heading | `clamp(34px, 4.2vw, 54px)`; `clamp(29px, 8vw, 34px)` on phone | 800 | 1.08 | `-.03em` |
| Section heading | 20px | 700 | 1.2 | normal |
| Body | 14px | 400 | 1.5 | normal |
| Control | 13px | 700 | 1.2 | normal |
| Secondary | 12px | 400–600 | 1.5 | normal |
| Compact label | 11px | 600–700 | 1.3 | `.08em` only where labels need separation |

Use the established Inter/system sans stack. Font weights are 400, 500, 600, 700, and 800. Avoid introducing intermediate weights or tighter tracking than `-.03em`. Inputs are at least 16px on phones to prevent focus zoom. Nutrition numbers and counters use tabular numerals.

## Layout

The spacing scale is 4, 8, 12, 16, 20, 24, 32, and 40px. Use `--space-*` variables for new gaps, margins, and padding. Standard panel padding is 24px on desktop, 20px on tablet, and 16px on phones. Related controls use 8–12px gaps; major panels use 16–20px; page heads sit 20–24px above content. The content width is capped at 1380px.

Desktop is above 900px, tablet is 701–900px, and phone is 700px and below. At tablet width, Today stacks its checklist and overview so neither becomes cramped. On phone, the sidebar becomes the existing six-item bottom navigation; each page has one content column. Horizontal workout and Food tab lists remain internally scrollable. Panels grow with their content. Keep bottom space outside the phone app frame so the fixed navigation does not cover the final controls.

Card widths follow their grids, with a 220px minimum for the leading Food summary card and a 104px minimum for workout day tabs. Standard panels and cards have no fixed height: content and 24/20/16px responsive padding determine their dimensions. The desktop sidebar uses the existing 250px width, reducing to 190px at narrow tablet widths.

## Elevation & Depth

Keep `--glass`, the existing translucent borders, backdrop blur, and `--shadow`. A stronger surface may be used for primary task areas, but new nested panels should have a distinct function. Maintain the present hover, focus, page-entry, and reduced-motion behavior.

## Shapes

Inputs and buttons use a 12px radius, list items 14px, ordinary cards 20px, and prominent panels 24px. Small status chips may remain pill shaped. Icons are 16px in buttons, 20px in navigation, and 28px in empty states. Standard controls are at least 44px tall; compact secondary controls are at least 40px tall.

## Components

- **Page head:** one heading scale across Today, Food, Fitness, Journal, Goals, and Affirmations. Preserve each page's content and actions.
- **Panel:** shared padding and corner scale with the existing glass fill. Height follows content.
- **Button:** keep primary, outline, and quiet styles; use the common height, padding, icon, and focus rules.
- **Field:** use the common height and padding; on phone, text is at least 16px.
- **Stats and nutrition cards:** use shared card padding and legible labels while retaining their own status indicators and data presentation.
- **Navigation:** retain the desktop sidebar and six-item phone bar with active states and touch-sized targets.

## Do's and Don'ts

- Use `design-system.css` tokens before adding a page-specific value. If a new value is genuinely needed in three or more places, add a shared token and document it here.
- Inspect every affected page at desktop (1440×900), tablet (820×1180), and phone (390×844) sizes, including populated states, before shipping a UI change.
- Preserve the glass aesthetic, color palette, navigation order, animation behavior, and all features. Refine geometry and readability without simplifying the dashboard.
- Avoid new one-off sizes, fixed card heights for variable content, clipped text, invisible overflow, and CSS overrides that silently compete with these shared rules.
