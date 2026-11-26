# Saudi Context

![Najdi mud-brick towers joined by circuit lines](.github/banner.png)

A reference library for AI agents on Saudi Arabic, culture, product localisation and regulation. The [guide index](skills/saudi-context/SKILL.md) lists every guide, with worked examples and sources.

## Install

```sh
npx skills add Etlaq/saudi-context-skill
```

For a local install, copy [the skill directory](skills/saudi-context) into your client’s skills folder and keep the repository checkout elsewhere. Private repositories require Git credentials.

## Field rules

Validation rules, input normalization, error keys, and test vectors for Saudi identifiers, phones, IBANs, and amounts live in [forms and fields](skills/saudi-context/references/localization/forms-and-fields.md) and its field guides ([identity](skills/saudi-context/references/localization/fields/identity.md), [contact and address](skills/saudi-context/references/localization/fields/contact-and-address.md), and [business and money](skills/saudi-context/references/localization/fields/business-and-money.md)). Rules for search text, vehicle plates, and Hijri conversion live in [search and discovery](skills/saudi-context/references/localization/search-and-discovery.md), [license plates](skills/saudi-context/references/localization/license-plates.md), and [calendar time](skills/saudi-context/references/core/calendar-time.md). Format and checksum checks confirm shape only; only the issuer can confirm identity or account ownership.

## Maintenance

See [AGENTS.md](AGENTS.md) for manual checks and monthly source review, and [agent scenarios](docs/agent-scenarios.md) for behavioral testing. Legal, tax and medical guides summarise published rules; consult a licensed professional for advice on specific facts.

## License

[Unlicense](LICENSE). The Saudi riyal symbol is SAMA artwork and subject to its terms. [Asset notice](skills/saudi-context/NOTICE.md)
