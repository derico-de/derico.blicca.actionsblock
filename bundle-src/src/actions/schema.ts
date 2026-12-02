/**
 * The Actions block's sidebar form.
 *
 * Two host facts shape it:
 *
 * 1. The schema function receives `{ props, formData, intl }`, not `{ data }`
 *    (`BlockSettingsForm.tsx` calls `schemaProp({ props, formData, intl })`).
 * 2. `BlockSettingsFormRenderer` keys its fields by ARRAY INDEX and re-runs
 *    this function on every change, so a conditional field must be LAST in
 *    its fieldset or React reuses one field's DOM node for another. The only
 *    conditional field here is the theme, and it is last.
 *
 * The category is the same select in every host by declaring `widget:
 * 'actions_select'`, which outranks `choices` in `Field.tsx`. Before cmsui
 * 1.0.0-alpha.15 only the Blicca editor registered a `choices` widget.
 */
import { getStyleFieldDefinitionsFromRegistry } from '@plone/helpers';

import { CATEGORIES, DEFAULT_CATEGORY } from './data';

export const ACTIONS_BLOCK_TYPE = 'actions';

const THEME_FIELD_NAME = 'theme';

/**
 * Themes are the host's palette, not ours — `themeField` returns
 * `null` where the host registers none, so the control is absent in Aurora
 * proper BY MECHANISM rather than by a flag we maintain.
 */
function themeField(data: Record<string, unknown>) {
  const definitions = getStyleFieldDefinitionsFromRegistry(THEME_FIELD_NAME, {
    data,
    blockType: ACTIONS_BLOCK_TYPE,
    fieldName: THEME_FIELD_NAME,
  }) as unknown[];
  if (!definitions.length) return null;
  // The editor fills the choices (None first, default `none`) from the
  // `block_style_fields` record, so the schema declares only the field.
  return { title: 'Theme', styleField: true };
}

export function ActionsSchema({
  formData = {},
}: { formData?: Record<string, unknown> } = {}) {
  const theme = themeField(formData);

  return {
    title: 'Actions',
    fieldsets: [
      {
        id: 'default',
        title: 'Default',
        fields: ['category', 'title'],
      },
      {
        id: 'styling',
        title: 'Styling',
        fields: ['blockWidth', ...(theme ? [THEME_FIELD_NAME] : [])],
      },
    ],
    properties: {
      category: {
        title: 'Actions',
        description: 'Which of the site’s action categories to list.',
        widget: 'actions_select',
        choices: CATEGORIES.map(([id, label]) => [id, label]),
        // NOT a storage guarantee — both renderers fall back to it themselves.
        default: DEFAULT_CATEGORY,
      },
      title: {
        title: 'Heading',
        description: 'Optional heading above the list.',
      },
      blockWidth: {
        title: 'Block width',
        widget: 'width',
        default: 'default',
        styleField: true,
      },
      ...(theme ? { [THEME_FIELD_NAME]: theme } : {}),
    },
    required: [],
  };
}

export default ActionsSchema;
