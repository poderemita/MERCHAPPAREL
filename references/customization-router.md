# Storefront customization router

Prefer the least complex Fourthwall-native solution that achieves the brand outcome.

## Level 1 — Native theme/site builder

Default. Use native layout, theme, collections, menus, image/video sections, product templates, fonts, colors, merchandising, integrations, and other supported settings when sufficient.

## Level 2 — Fourthwall Custom Code section

Use when a specific branded section or interaction cannot be achieved cleanly with native sections. Current developer docs support HTML + Liquid with scoped CSS/JavaScript in Custom Code sections and expose objects such as collections/products/membership tiers. Reverify the current object/filter surface before implementation.

Avoid turning a simple storefront into a custom-code maintenance project.

## Level 3 — Storefront API / custom frontend

Use only when the user's desired experience genuinely requires a custom frontend, custom cart logic, or external application architecture. This is not the default for a brand-creator project.

## Level 4 — Platform/Channel APIs / app architecture

Use for programmatic multi-shop, agency/platform, app, or deep automation workflows—not merely because APIs exist.

## Decision rule

Native before custom code; custom code before custom frontend; custom frontend/API only when the business requirement justifies the additional complexity.
