# Changelog

## 1.0.0a11 (unreleased)


- Nothing changed yet.


## 1.0.0a10 (2027-01-02)


- Repair `locales/update.py`. It runs from any directory, picks up new texts on
  the first run, and keeps the translations when i18ndude cannot read a file.


## 1.0.0a9 (2026-12-29)


- Show screenshots in the README.


## 1.0.0a8 (2026-12-03)


- Rename the block background style field to `theme`: the schema field, the
  stored block value and the wrapper attribute `data-style-theme`. Requires
  a `plone.blicca.auroraeditor` with upgrade step 1014, which moves stored
  `backgroundColor` values on every page; this add-on needs no migration.
- Background choices, with None first, now come from the editor and its
  `block_style_fields` record, not from this block's schema. Requires a
  `plone.blicca.auroraeditor` with that record.
- Read a block's background from the `data-style-background-color` attribute
  that the editor writes on the block wrapper, not from the class
  `has--backgroundColor--<id>`. Requires a `plone.blicca.auroraeditor` with
  the `block_style_fields` record.
- Tests and e2e fixtures store the page body the way the editor now does:
  in the `main` region with `"@type": "plate"`, not in `__somersault__`,
  and keep the region out of `blocks_layout`. Requires
  `plone.blicca.auroraeditor>=2.0.0a1`, whose upgrade step 1011 moves
  stored pages, and plone.restapi 10.3.0.


## 1.0.0a7 (2026-11-30)

- Develop and test against the `@plone/*` packages the editor ships
  (`@plone/cmsui` 1.0.0-alpha.19).
- A test fails when a component uses an editor utility class that is in none
  of those packages, since the editor's sheet then lacks it.
- Add a self-contained browser test: `invoke e2e` starts its own Plone through
  a plone.app.testing layer and checks the Actions block in the Aurora editor.
  Python 3.10 is no longer supported, as `plone.blicca.auroraeditor` already
  required 3.11.
- Keep compiled CSS and JavaScript out of Git diffs; the generated files
  remain tracked and ship with the package.


## 1.0.0a6 (2026-10-16)


- Ship the block's stylesheet minified. The blocks view links it outside
  Plone's resource registry, so nothing minified it on the way to the page.
  The build strips comments and whitespace; every value ships as written.


## 1.0.0a5 (2026-10-16)


- The descriptions call the Actions block a Plone block, not an Aurora block.


## 1.0.0a4 (2026-10-12)

- pre-commit leaves build output and scaffold metadata alone.


## 1.0.0a3 (2026-10-10)

- Drop the retired `block_api` from the Actions block record; needs
  plone.blicca.auroraeditor 1.0.0a4 (upgrade step 1003 deletes a left-over
  record).


## 1.0.0a2 (2026-10-10)

- Declare block-api 2.0 for the Plate 53 editor (upgrade step 1002). A 2.0
  host skips every 1.x declaration. The bundle needs no rebuild: it imports
  none of the `platejs` names 2.0 removed.


## 1.0.0a1 (2026-10-04)

- The uninstall and upgrade profiles are out of the Add-ons control panel
  again. `HiddenProfiles` named them all along, but the `INonInstallable`
  utility was never registered in `configure.zcml` — and the panel (and
  `GET /@addons`) only ever sees the class through that registration, so the
  list was inert and `derico.blicca.actionsblock.upgrades` was offered as an installable
  add-on of its own. Installing an upgrade profile by hand imports its XML
  without moving the recorded profile version, leaving the site behind what it
  actually has. The test reads the list out of the utility registry now,
  where the control panel reads it, instead of instantiating the class — which
  is why it stayed green through all of this.

- Render on every edit surface and every carrier, not only on a page's own
  `@@aurora-edit`. The catalog transformers are registered for any context
  (an inherited footer is serialized against its carrier, which need not have
  the `IBlocks` behavior), and the canvas strips any `@@<view>` from the path
  before asking `@actions` (`@@edit-footer`, `@@edit-metadata`, and whatever
  comes next). Both defects showed as an actions block with nothing in it.

- Initial release: the Actions block (`@type: actions`) — one of Plone's six
  stock action categories listed as links, chosen in the sidebar, with an
  optional heading. Renders under Blicca (`@@aurora-block-actions`) and in
  Aurora proper (the React `view`) from one anatomy and one scope-wrapped
  stylesheet; the catalog of every category is derived on load by the
  server's serialization transformer and never persisted.
