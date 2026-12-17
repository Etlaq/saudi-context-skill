![Najdi mud-brick towers connected by circuit lines](.github/banner.png)

<h1 align="center">Saudi Context</h1>

<p align="center">
  An AI agent skill for writing Saudi Arabic, building bilingual products, and navigating everyday life in Saudi Arabia.
</p>

<p align="center">
  <a href="skills/saudi-context/SKILL.md">Guide index</a> ·
  <a href="skills/saudi-context/references/examples">Worked examples</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

## Install

```sh
npx skills add Etlaq/saudi-context-skill
```

For a manual install, copy the [saudi-context folder](skills/saudi-context) into your agent’s skills directory.

## Try it

**Design an Arabic homepage**

> Design a Saudi watch repair homepage. Let customers check their district. Show the Arabic copy and layout on desktop and mobile, including the state when coverage is unknown.

**Explore different ways to browse**

<blockquote dir="rtl" lang="ar">
أتذكّر صوت الشاعر وناسي اسمه. عندنا مقاطع صوتية وعناوين القصائد وأسماء الشعراء. كيف ألقى القصيدة من جوالي؟ عطِني فكرتين مختلفتين. أبي أرجع للنتائج من غير ما ينقطع الصوت.
</blockquote>

[See how to write an open design brief](skills/saudi-context/references/localization/interface-design.md#writing-a-design-prompt) · [Compare 23 recent design skills](skills/saudi-context/references/citations/localization/interface-design.md#design-skill-comparison)

**Review a checkout**

> A customer pastes `٠٥٠ ١٢٣ ٤٥٦٧` into our Arabic checkout. Show what to display, what to store, and how to handle an incomplete number.

**Write a delivery update**

<blockquote dir="rtl" lang="ar">
تأخر الطلب نص ساعة. اكتب للعميل رسالة واتساب قصيرة باللهجة السعودية، وخلّ له الخيار ينتظر أو يلغي الطلب.
</blockquote>

**Check a deadline**

> Our offer says «قبل الجمعة» in Arabic and “through Friday” in English. Do they end at the same time in Riyadh? Rewrite both versions so Friday is included.

## Explore the guides

| What you’re working on | Where to start |
| --- | --- |
| Arabic writing | [Dialects](skills/saudi-context/references/language/dialects.md) · [Writing style](skills/saudi-context/references/language/arabic-slop.md) · [Bilingual copy](skills/saudi-context/references/language/transcreation.md) |
| Website and app design | [Art direction](skills/saudi-context/references/localization/interface-design.md) · [Responsive layouts](skills/saudi-context/references/localization/responsive-layout.md) · [42 design references](skills/saudi-context/references/citations/localization/interface-design.md) |
| Product development | [RTL interfaces](skills/saudi-context/references/localization/arabic-ui.md) · [Forms](skills/saudi-context/references/localization/forms-and-fields.md) · [Payments](skills/saudi-context/references/localization/payment-ux-and-integration.md) |
| Daily life and public services | [Government services](skills/saudi-context/references/core/government-services.md) · [Calendars and time](skills/saudi-context/references/core/calendar-time.md) · [Agent permissions](skills/saudi-context/references/core/agent-operations.md) |
| Business and compliance | [Operations](skills/saudi-context/references/business/operations.md) · [Data protection](skills/saudi-context/references/compliance/data-protection.md) · [VAT and e-invoicing](skills/saudi-context/references/compliance/tax-einvoicing.md) |
| Industry guidance | [Food delivery](skills/saudi-context/references/sectors/food-delivery-safety.md) · [Housing](skills/saudi-context/references/sectors/tenant-and-housing-rights.md) · [Fintech](skills/saudi-context/references/sectors/fintech.md) |

For a complete example, follow the [mobile sign-up flow](skills/saudi-context/references/examples/signup-flow.md) from phone verification to consent, or browse [Arabic and English message templates](skills/saudi-context/references/examples/transactional-messaging-and-states.md).

## How it works

The [skill index](skills/saudi-context/SKILL.md) directs the agent to one or two relevant guides. Each guide is Markdown, with [sources](skills/saudi-context/references/citations) kept separately for fact-checking. [Evidence labels](skills/saudi-context/references/core/sources.md) flag estimates, secondary sources, and details that need verification.

Check current official guidance and consult a qualified professional for legal, tax, immigration, or medical decisions.

## Contributing

Read the [editing checklist](AGENTS.md), check [open research questions](research/coverage-gaps.md), and test changes against the [agent scenarios](docs/agent-scenarios.md).

## License

Released under the [Unlicense](LICENSE). The Saudi riyal symbol remains subject to [SAMA’s terms](skills/saudi-context/NOTICE.md).
