# Design System Strategy: The Precise Laboratory

## 1. Overview & Creative North Star
**Creative North Star: "The Clinical Architect"**

This design system moves beyond the generic "SaaS dashboard" by treating data as a high-value specimen. It avoids the cluttered, boxed-in look of traditional tech interfaces in favor of an expansive, architectural layout. The "Clinical Architect" philosophy relies on the tension between extreme whitespace and razor-sharp technical accents. 

To break the "template" look, we employ **intentional asymmetry**. Large-scale data visualizations should not always be centered; they should be anchored by heavy-weighted typography on the left and expansive "breathing rooms" on the right. This creates a sense of mathematical precision and editorial authority, making the machine learning insights feel curated rather than just "displayed."

---

## 2. Colors & Surface Logic
The palette is a study in high-key neutrals, designed to make the `#2563EB` technical blue feel like a surgical laser—used only where precision matters.

### The "No-Line" Rule
Traditional 1px borders are strictly prohibited for defining primary sections. Instead, use **Tonal Containment**. Boundaries are created by the juxtaposition of `surface` (#f7f9fb) against `surface-container-low` (#f2f4f6). This creates a "molded" look, as if the interface was carved from a single block of material rather than assembled from parts.

### Surface Hierarchy & Nesting
Depth is achieved through a "Paper-on-Stone" layering technique:
*   **Base Layer:** `background` (#f7f9fb) for the overall canvas.
*   **Structural Zones:** `surface-container` (#eceef0) for sidebars or utility panels.
*   **Active Workspaces:** `surface-container-lowest` (#ffffff) for the primary dashboard cards to provide maximum "pop" and perceived cleanliness.

### The "Glass & Gradient" Rule
For floating modals or pop-over menus, utilize **Glassmorphism**. Use `surface-container-lowest` at 80% opacity with a `20px` backdrop-blur. This ensures that the ML data beneath remains visible but diffused, maintaining the "Airy" personality. For primary CTAs, apply a subtle linear gradient from `primary` (#004ac6) to `primary_container` (#2563eb) at a 135-degree angle to add a "liquid" professional polish.

---

## 3. Typography
We use **Inter** not just for legibility, but as a structural element.

*   **Display & Headline (The Technical Authority):** Use `display-md` and `headline-lg` with tight tracking (-0.02em) and `Font-Weight: 600`. These should be used sparingly to anchor the start of a data flow.
*   **Title & Body (The Insight):** `title-md` is your primary tool for card headers. `body-md` handles the data labels.
*   **Labels (The Metadata):** `label-sm` should be used for secondary ML metrics (e.g., "Confidence Score") and should always be in `on_surface_variant` (#434655) to maintain a clear hierarchy.

**The Editorial Scale:** To emphasize a key ML result, jump from a `label-sm` directly to a `display-sm` value. This high-contrast jump creates an editorial "moment" that highlights the most important takeaway for the user.

---

## 4. Elevation & Depth
In this system, shadows are an admission of failure in tonal layering. They must be used with extreme restraint.

*   **The Layering Principle:** A `surface-container-lowest` card sitting on a `surface-container-low` background is our standard for separation. No shadow required.
*   **Ambient Shadows:** If a component must float (e.g., a dropdown), use a shadow with a `40px` blur and `4%` opacity, tinted with `primary` (#004ac6). This mimics a clean, laboratory-grade light source.
*   **The "Ghost Border" Fallback:** Where accessibility requires a boundary, use a "Ghost Border": 1px stroke using `outline_variant` (#c3c6d7) at **15% opacity**. It should be felt, not seen.

---

## 5. Components

### Buttons
*   **Primary:** Gradient fill (`primary` to `primary_container`), `0.375rem` (md) radius, white text.
*   **Secondary:** Ghost style. No fill, Ghost Border (15% opacity), `primary` text.
*   **Tertiary:** Text only, bolded, with a 2px underline that only appears on hover.

### Inputs & ML Parameter Controls
*   **Fields:** Background: `surface_container_highest` (#e0e3e5). No border. On focus, transition the background to `surface_container_lowest` (#ffffff) and add a 1px `primary` bottom-border only.
*   **Chips:** Use `secondary_container` (#acbfff) with `on_secondary_container` text. Keep corners "lg" (0.5rem) for a softer, modern tech feel.

### Cards & Lists
*   **Rule:** **Zero Dividers.** To separate list items, use a `12px` vertical gap. For distinct sections within a card, use a subtle background shift to `surface_variant` (#e0e3e5) or simply increase the whitespace. 
*   **ML Accuracy Gauges:** Custom component using semi-circular strokes. Use `primary` for the "hit" and `surface_container_high` for the "track."

---

## 6. Do's and Don'ts

### Do
*   **Do** use asymmetrical margins. A dashboard with a 40px left margin and an 80px right margin creates a sophisticated, modern layout.
*   **Do** use `primary` (#2563EB) strictly for interactive elements or successful ML states.
*   **Do** embrace "The Void." If a screen only has one insight, let it sit in the center of a vast `surface` area.

### Don't
*   **Don't** use solid black (#000000). Use `on_surface` (#191c1e) for all "black" text to keep the palette soft.
*   **Don't** use 100% opaque borders. They break the "Airy" feel and create visual "noise" that distracts from the data.
*   **Don't** use standard "Drop Shadows." If it looks like a default plugin setting, it is wrong for this system.