# ASCEND UI instructions

Read `DESIGN.md` and `design-system.css` before changing any interface. Treat the shared tokens and component rules there as the source of truth for typography, spacing, radii, icon sizes, alignment, and breakpoints.

Preserve ASCEND's existing premium glassmorphism aesthetic, cool color palette, six pages, navigation, animations, features, and behavior. Refine existing layouts without redesigning or simplifying the dashboard. Keep page-specific CSS in its current file when appropriate, but put reusable values and rules in `design-system.css`; avoid adding another late override for an existing shared rule.

Use the 4px spacing scale and the documented type roles. Panels must grow with their content. Keep controls usable by touch and inputs at least 16px on phones. Verify any UI change in a browser at 1440×900, 820×1180, and 390×844, including the affected page's interactive state. Check for clipping, overflow, misalignment, and navigation overlap. Run the relevant existing tests before committing.
