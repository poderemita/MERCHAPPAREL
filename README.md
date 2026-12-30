<p align="center">
  <img src="assets/logo-preview.png" alt="MERCHAPPAREL" width="625">
</p>

# MERCHAPPAREL

A Codex skill for designing clothing, uniforms, and creator merchandise. It helps you choose a product, prepare artwork for the supplier’s print method, and turn the design into mockups, lookbooks, and social posts.

A graphic can look great on a mockup and still print poorly. MERCHAPPAREL checks the artwork at its intended print size, flags missing garment panels, and tells you what still needs review in the supplier’s designer or on a physical sample.

## Who it’s for

| Audience | What you can create |
| --- | --- |
| Fashion designers and apparel brands | T-shirts, hoodies, activewear, and coordinated collections |
| Businesses, schools, and sports teams | Staff uniforms, team jerseys, and event apparel |
| Creators, musicians, and communities | Branded merchandise, accessories, and limited releases |
| Print shops and production teams | Artwork checks, panel maps, and supplier handoff notes |
| Agencies and e-commerce teams | Product mockups, campaign photography concepts, PDF lookbooks, and social carousels |

The skill includes supplier guides for **Yoycol, Fourthwall, and Printful**. It can research other suppliers and asks before saving new supplier information. Always confirm the exact product, variant, and print area before production.

## Get started

Clone this repository into your personal Codex skills directory. If you already have a folder named `merchapparel`, back up your custom supplier records before updating it.

```sh
git clone https://github.com/poderemita/MERCHAPPAREL.git "$HOME/.codex/skills/merchapparel"
```

Start a new Codex session and mention `$merchapparel`. Attach your artwork, product link, or supplier template when available.

> $merchapparel Compare two hoodies for a staff uniform. Check fabric, fit, and embroidery options, then list what we should verify on a sample.

> $merchapparel Check my all-over print jersey against the attached panel template. Identify any missing pieces before I upload it.

> $merchapparel Turn this approved T-shirt design into a five-image Instagram carousel. Keep the logo size and placement consistent.

**US English is the default** for instructions, questions, and deliverables. You can request another language for the whole project or just one item. Brand names and supplied artwork text stay intact unless you request a change.

## Optional technical checks

For local checks, use Python 3.11 or later in a virtual environment outside the skill folder. From the repository root, run

```sh
python -m pip install -r requirements.txt
python scripts/release.py
python tests/regression.py
```

See the [print review guide](references/engineering.md) and [panel template](templates/panels.json) for production checks. Image generation and document exports depend on the tools available in your Codex session. A simulated image or a successful file check cannot establish physical fit, color, or print quality.
