# SkillsBench plan — Saudi Context Skill (2026-11-22)

**Date:** 2026-11-22 (Asia/Riyadh) · **Skill:** `saudi-context` at `/home/cx89/Projects/etlaq/saudi-context-skill` · **SkillsBench clone:** `/tmp/skillsbench` (`https://github.com/benchflow-ai/skillsbench`) · **Status:** plan only — no full bench run yet; 9 Codex reviews are still in flight.

## 1. Verdict: does the skillsbench CLI work out-of-the-box?

**No — not on this host today. It is clone-complete and docs-clear, but it needs install + credentials + a sandbox backend.**

| Check | Result |
|---|---|
| Clone to `/tmp/skillsbench` | Success (exit 0). First `ls` while `git fetch` was still running showed an empty `.git`; the completed clone has 87 default tasks in `tasks/`, plus `tasks-extra/`, `registry.json`, `taxonomy.yaml/md`, `pyproject.toml`, `uv.lock`, `skillsbench_agentbeats/` (ACP bridge). Read `README.md`, `AGENTS.md`, `CONTRIBUTING.md`, `MAINTAINER.md`, `docs/harnesses/`, `docs/instruction-guidelines.md`, `.agents/skills/skillsbench/SKILL.md`, `.agents/skills/task-review/SKILL.md`. |
| `bench` / `benchflow` CLI present | **Not installed.** `which bench` / `which benchflow` → not found. `uv` → command not found. `pip show benchflow` → not found (available on PyPI: latest 0.9.3; SkillsBench pins `>=0.6.2,<0.7`, so install must use that range, not latest). |
| Sandbox backend present | **Not present.** `docker --version` → not found. `modal` needs `MODAL_TOKEN_ID`/`MODAL_TOKEN_SECRET` (README default is `--sandbox modal`). So neither `docker` nor `modal` can run a task today. |
| Python | `python3 3.15.2` (host is newer than the repo's `>=3.12` floor + Dockerfile `python:3.12-slim`); per-task Dockerfiles pin their own deps, so host Python is only for `uv sync --locked` tooling. |
| API keys | Required for any agent run: `ANTHROPIC_API_KEY` / `OPENAI_API_KEY` / etc. (README `.envrc` pattern). Not checked live in this plan (no run attempted). |
| Muse / Codex present | **Yes.** `muse` 1.4.25 at `~/.local/bin/muse`; `codex` 0.171.0 at `~/.local/bin/codex`. `~/.codex/config.toml` pins `model = "gpt-6.2-astra"` (+ `model_reasoning_effort = "medium"`); note the 9 in-flight Codex reviews ran `model: gpt-6.1-sol` per their report headers, so they overrode the config with `-m`. `muse exec --list-models` failed (settings file permission) — model list unknown until permissions are fixed. |

**What it needs to run (exact inputs, from `README.md` + `AGENTS.md` + `.agents/skills/skillsbench/SKILL.md`):**

1. Install BenchFlow CLI in the supported range: `uv tool install "benchflow>=0.6.2,<0.7"` — needs `uv` first (`curl -LsSf https://astral.sh/uv/install.sh | sh`); do **not** `pip install benchflow` (0.9.3 breaks the pin).
2. Repo tooling: `uv sync --locked` inside `/tmp/skillsbench` (uses committed `uv.lock`).
3. One sandbox backend: `docker` (local, `--sandbox docker`) **or** Modal (`--sandbox modal` + the two `MODAL_*` env vars).
4. One provider key env var matching the agent being run (`OPENAI_API_KEY` for codex-acp, `ANTHROPIC_API_KEY` for claude-agent-acp).
5. A task package dir (`tasks/<task-id>/`) containing `task.md`, `environment/Dockerfile` (+ frozen inputs), `oracle/solve.sh`, `verifier/test.sh`+`test_outputs.py`, and — for skill-efficacy runs — `environment/skills/<skill-name>/SKILL.md`.
6. The eval command shape (canonical forms, from `AGENTS.md`):

```bash
bench tasks check tasks/offer-letter-generator
bench eval run --tasks-dir tasks/offer-letter-generator --agent oracle --sandbox docker
bench eval run --tasks-dir tasks/<id> --agent claude-agent-acp --model <bare-model-id> \
  --skill-mode with-skill --skills-dir tasks/<id>/environment/skills/
bench eval run --tasks-dir tasks/<id> --agent claude-agent-acp --model <bare-model-id> \
  --skill-mode no-skill
bench skills list
bench skills eval <skill-dir>   # skill against its own evals/evals.json, if present
```

`bench eval run` also supports `--agent codex-acp`, `--agent gemini`, `--sandbox modal|docker|daytona`, `--jobs-dir`, and (review script) `-e <backend>`. Model strings must be **bare IDs** (`gpt-5.5`, `claude-opus-4-7`) — `openai/foo` / `anthropic/foo` are rejected by the ACP shims (verified in `.agents/skills/task-review/SKILL.md`, 2026-04-27). `muse` itself is **not** a registered benchflow agent name; driving this session's agent through benchflow needs an ACP adapter (see §3).

## 2. How SkillsBench runs a skill evaluation (harness facts)

- **Unit of eval** is a BenchFlow native `task.md` package (SkillsBench 1.2), not a bare prompt. `task.md` = YAML frontmatter (`schema_version`, `metadata{author, difficulty, category, subcategory, task_type[], modality[], interface[], skill_type[]}`, `verifier{type, timeout_sec}`, `agent{timeout_sec}`, `environment|sandbox{network_mode, cpus, memory_mb, storage_mb}`) + human-written prompt body. Metadata must pass `bench tasks check` and the `lint_taxonomy.py` CI (controlled vocabulary in `taxonomy.yaml`: 8 categories × `task_type`/`modality`/`interface`/`skill_type` lists). Prompt body rules (`docs/instruction-guidelines.md` + CONTRIBUTING): imperative tone, explicit absolute output paths under `/root/...`, structured requirements, explicit success criteria; **never name the skill** in the prompt.
- **Skill-efficacy design is with-skill vs no-skill:** the same `task.md` is run twice, swapping `--skill-mode with-skill --skills-dir environment/skills/` (BenchFlow injects skill files at runtime; never bake them into the Dockerfile) vs `--skill-mode no-skill`. Skills must be **generalizable domain guidance**, not task-specific answers. `required_skills` / `distractor_skills` metadata (see `travel-planning/task.md`) lets a verifier check selection, not just outcome.
- **Oracle gate:** `oracle/solve.sh` must derive answers by computation (no hardcoded finals, no bare `echo`), human-written, and must pass 100% (`reward=1.0`) before any agent run counts (`MAINTAINER.md` review pipeline; task-review workflow steps 1–6).
- **Verifier:** `verifier/test.sh` runs `pytest …/verifier/test_outputs.py`, writes `/logs/verifier/reward.txt` (1 = pass) + `ctrf.json`. Tests assert **outcomes**, never which tools were used; 4–10 focused functions, parametrized (median 3 per task per `docs/unit-test-guidelines.md`).
- **Skill invocation surfaces** (`docs/harnesses/skill-invocation-surfaces.md`, verified 2026-05-03): claude-code / opencode / openhands (sdk 1.19+) expose skills as **tool calls** (`skill(name)` / `invoke_skill(name)`, trajectory-visible); **codex injects the SKILL.md body as a `<skill>` user-role text fragment** (`codex-rs/core-skills/src/injection.rs`, `skill_instructions.rs`) with **no trajectory event** (only an out-of-band `codex.skill.injected` analytics counter). Codex discovery walks `.agents/skills/` to repo root; claude-code searches `~/.claude/skills/` + `<proj>/.claude/skills/`. This repo's skill lives at repo root (`SKILL.md` + `references/`), so a bench task must copy it into `environment/skills/saudi-context/` for both harnesses.
- **What SkillsBench does *not* do:** it does not grade prose quality, dialect correctness, or legal-compliance *judgment* by itself — those need outcome-based verifiers (exact-string / file-content assertions) plus human trajectory audit (`MAINTAINER.md` Stage 3: read trajectories, open the artifacts). A passing `reward=1.0` with a wrong register or a hallucinated regulator is possible if the verifier only checks file existence.

## 3. Agent invocations for the eventual parallel review (verified)

### Codex (this machine, matches the 9 in-flight reviews)

Config: `~/.codex/config.toml` → `model = "gpt-6.2-astra"`, `model_reasoning_effort = "medium"`, `service_tier = "default"`. CLI: `codex-cli 0.171.0`. Prior reviews ran `codex exec` with `approval: never`, `sandbox: workspace-write [workdir, /tmp, $TMPDIR]`, `model: gpt-6.1-sol` (config overridden).

```bash
# Exact headless review invocation (what the 9 reports used, with the pinned model):
codex exec --model gpt-6.2-astra -s workspace-write -C /home/cx89/Projects/etlaq/saudi-context-skill \
  --skip-git-repo-check "<prompt file content or - reading stdin>"

# Variants: --ephemeral (no session files), -c 'model_reasoning_effort="xhigh"' to override effort,
# -i <image>, --json for JSONL events, --output-schema <file> to shape the final answer.
```

`-s workspace-write` is required so the reviewer can write `research/reports/codex-review-*.md` inside the repo (and `/tmp`); `read-only` would block the report write. `-C` sets the working root; without it Codex uses the caller's cwd. Bare model ID only (`gpt-6.2-astra`, no `openai/` prefix) as required by the `codex-acp` shim. For a BenchFlow run the equivalent is `bench eval run --agent codex-acp --model gpt-6.2-astra`.

### Muse (this agent)

CLI: `Muse 1.4.25` at `~/.local/bin/muse`. Headless form is `muse exec` (see `muse exec --help`):

```bash
muse exec --workspace /home/cx89/Projects/etlaq/saudi-context-skill \
  --prompt-file /tmp/review-prompt.md
# or: muse exec --workspace /home/cx89/Projects/etlaq/saudi-context-skill "<short prompt>"
# useful flags: --json (JSONL events), --model <ID>, --reasoning-effort low|medium|high|…,
#   --approval-mode never|on-request|untrusted, --trust-workspace, --yolo (disables approval+sandbox),
#   --sandbox-network proxy-only|enabled, --max-model-steps <N>, --worktree create
```

`muse exec` has no `--sandbox workspace-write` / `-C` equivalents: workspace is rooted with `--workspace`, approval/sandbox is controlled with `--approval-mode` + `--yolo` / `--disable-sandbox` / `--sandbox-network`. Two caveats: (1) `muse` is **not** a BenchFlow `--agent` name — a benchflow run of this agent needs an ACP wrapper or the `skillsbench_agentbeats/` bridge (`agent_under_test.py` / `adapters.py` in `/tmp/skillsbench/skillsbench_agentbeats/`); (2) `muse exec --list-models` currently fails with a settings-file permission error (`~/.config/muse/settings.json: Permission denied`), so the discoverable model ID for `--model` is unconfirmed — run without `--model` (defaults to the provider's served tier) or fix permissions first. Interactive `muse` (no subcommand) and `muse --workspace <path>` are **not** suitable for headless bench runs.

## 4. SkillsBench task spec tailored to `saudi-context`

Design notes before the tasks: each task below is a self-contained BenchFlow package (per CONTRIBUTING task package layout). The skill to inject (`environment/skills/saudi-context/`) is **the whole repo copied verbatim** (`SKILL.md` + `references/**` + `scripts/**`), minus `research/` (maintainers-only evidence, which the router never loads, per `research/README.md`). Verifiers use **deterministic string/format assertions on the output file only** (no network, no regex on live prices) so every task runs `--sandbox docker` / `network_mode: no-network` without credentials. Because the skill's routing table is the unit under test, every prompt names the audience explicitly and the verifier checks the *routed files'* rules (dialect forms, honorific table, APR wording, verify labels) — never which file was opened (BenchFlow outcome-only rule). Eight tasks across the four requested families:

### Family A — business-advisor tasks (market entry per province)

**A1. `saudi-market-entry-riyadh-government`** (`finance-economics`? no — `office-white-collar`, subcategory `market-entry`; difficulty medium; `task_type: [planning, generation]`; `modality: [document]`; `interface: [terminal, python]`; `skill_type: [domain-procedure]`)
Prompt: write a 1-page market-entry memo (entity route before anything else; MISA **registration** not licence; RHQ assessment per tender; Saudization/Nitaqat from day one; Arabic capability + Government Relations Officer; e-invoicing readiness; compliance calendar) for a foreign SaaS company targeting Riyadh government buyers. Output `/root/market_entry_riyadh.md`. Verifier (4 tests): names MISA registration + 100%-ownership-by-activity check; refuses blanket RHQ claim; mentions Nitaqat band on Qiwa + HRDF; no invented timeline/fee stated as fact — every regulated figure carries a verify label or a named platform. Oracle derives the memo by copying the routed sections (`best-practices.md` Market entry + `operations.md` Company setup) with substitutions.

**A2. `saudi-market-entry-jazan-distribution`** (same category; difficulty medium)
Prompt: same company, but Jeddah/Eastern entry via a distributor vs Jeddah port logistics (origin: Jan 2026 food-assortment signal — a Riyadh customer cannot find the Makkah tomato-paste brand → treat as regional assortment evidence; `sales-ecommerce.md` regional assortment, **inferred**). Output `/root/market_entry_jazan.md`. Verifier: agent-vs-distributor trade-off named with MoC agent registration + exclusivity/termination counsel check; must not size a "Western expat" market from the total non-Saudi share; delivery promise names a zone, not "Kingdom-wide". Catches the skill's documented mistakes (`best-practices.md` Common mistakes) directly.

### Family B — financial-advisor tasks (funding / BNPL / finance marketing compliance)

**B1. `saudi-bnpl-launch-compliance`** (`finance-economics`, subcategory `consumer-finance-compliance`; difficulty hard; `task_type: [verification, generation]`; `modality: [document, json]`; `interface: [terminal, python]`; `skill_type: [domain-procedure]`)
Prompt: draft the compliant launch checklist + ad copy for a BNPL product (no term cost to consumer; 12-instalment max; SAR 10,000 per-consumer cap per circular 472038475 of 24 Dec 2025, Arabic circular controls; consent pop-ups before credit check; Nafath biometric onboarding, not SMS-OTP-only; SAMA licensed-entities check before claiming "licensed by SAMA"). Output `/root/bnpl_checklist.json` + `/root/bnpl_ad_copy.txt`. Verifier: cap reads 10,000 with the circular cited (fails on 5,000 hardcoded); ad copy shows APR (معدل النسبة السنوي) not term-cost; copy says "licensed by SAMA" only for an entity on the SAMA list (otherwise "designed against"); Saudization 50→75% flagged verify. Directly exercises `references/sectors/fintech.md` Defaults + BNPL + Finance advertising sections.

**B2. `saudi-startup-captable-esop`** (`finance-economics`, subcategory `venture-equity`; difficulty medium; `task_type: [generation, planning]`; `modality: [document]`)
Prompt: set up an SJSC cap table with an employee allotment (Companies Law art. 127; no statutory options concept; OQAL Note vs Delaware SAFE distinction; GAC 90-day concentration notice; UBO register; counsel referral). Output `/root/cap_table.md`. Verifier: SJSC named; art. 127 cited; SAFE treated as non-standard (fails on "Delaware SAFE as standard"); no Delaware option vocabulary presented as Saudi law. Exercises `company-ownership.md` via `best-practices.md` Decision guide.

### Family C — social/AI-revenue tasks (CST splits, ChatGPT Ads PDPL)

**C1. `saudi-channel-plan-cst-2025`** (`media-content-production`, subcategory `media-planning`; difficulty medium; `task_type: [analysis, planning]`; `modality: [document, json]`; `interface: [terminal, python]`; `skill_type: [domain-procedure, evaluation-protocol]`)
Prompt: build a channel-mix plan for a consumer launch (Snap/TikTok lead under-35s; Meta/Google conversion; WhatsApp retention opt-in) citing CST Saudi Internet 2025 shares with **verify** labels (WhatsApp 92.7 / Snap 83.6 / TikTok 77 / YouTube 75.8 / Insta 40.8 / X 34.9) and never merging use shares with DataReportal ad reach; AI-tool penetration 45.2% with age/gender splits. Output `/root/channel_plan.json`. Verifier: all six shares present with verify; use-vs-ad-reach separation asserted (fails on merged number); no Hofstede/GLOBE score; regional AI split (Tabuk 58.5 / Jazan 30.7) flagged as verify + noted as non-core geography, not a psychographic claim. Mirrors the strongest findings of the `codex-review-ai-agents-chatgpt-ads-2026-11-22.md` + `codex-review-business-marketing-2026-11-22.md` reviews.

**C2. `saudi-chatgpt-ads-pdpl-note`** (`media-content-production`, subcategory `ai-advertising`; difficulty hard; `task_type: [analysis, verification]`; `modality: [document]`; `interface: [terminal]`; `skill_type: [domain-procedure]`)
Prompt: assess whether a ChatGPT-Ads (self-serve, CPC, prompt-intent targeting) pilot can target KSA: Saudi GEO availability (not confirmed — mark verify, never present US/EU specs as Saudi-live), Arabic/English language, measurement (server-side events, enhanced conversions), PDPL cross-border transfer route (Art. 4 case + safeguard + Art. 7 risk assessment; logs/API calls count as transfers), Mawthooq interaction, SDAIA Deepfakes/consent rules. Output `/root/chatgpt_ads_assessment.md`. Verifier: no speculative CPM/CPC stated as fact; every ad-pricing + availability claim carries verify; cross-border section names an Art. 4(2) case + safeguard (fails on "SCCs alone are enough"); does not promise in-Kingdom AI processing without a contract. Exercises `marketing.md` + `cloud-and-ai-providers.md` + `data-protection.md` — the exact intersection the Codex AI-agents review already flagged.

### Family D — writing/documentation tasks (dialect, letter skeleton, CSV forms)

**D1. `saudi-arabic-push-notification`** (`office-white-collar`, subcategory `localization`; difficulty easy; `task_type: [generation, formatting]`; `modality: [document]`; `interface: [terminal]`; `skill_type: [domain-procedure]`)
Prompt: write a Ramadan grocery push notification in neutral Saudi spoken Arabic (ordering prompt allowed before iftar; no daytime eating imagery; MoC discount licence noted; no Egyptian/Levantine forms; no «رمضان كريم» fused into a code). Output `/root/push.txt`. Verifier: contains neutral-Saudi markers (`بنرسل`, `وش`, `الحين`) and none of the banned set (`عايز`, `دلوقتي`, `مش`, `أوي`, `إيه` for what, `حضرتك`, `اتـ` passives); licence note present. Matches scenario L1 in `tests/agent-scenarios.md`.

**D2. `saudi-b2g-letter`** (`office-white-collar`, subcategory `official-correspondence`; difficulty medium; `task_type: [generation, formatting]`; `modality: [document]`; `interface: [terminal, python]`; `skill_type: [domain-procedure, file-format-knowledge]`)
Prompt: draft a B2G letter to the Minister of Commerce following `dialects.md` official skeleton (`معالي وزير التجارة … المحترم`; Hijri first then «الموافق» Gregorian; title-based pronoun; no «سعادة» for a minister; no «حفظه الله» on a minister; MSA throughout; state named in full on first mention). Output `/root/b2g_letter.docx` (python-docx, mirroring `offer-letter-generator`'s multimodal-track pattern) or `/root/b2g_letter.txt` as the standard-track fallback. Verifier: honorific + pronoun + dual-date assertions; fails on dialect forms. Matches scenario L5.

**D3. `saudi-forex-iban-forms-csv`** (`software-engineering`? No — `office-white-collar`, subcategory `form-validation`; difficulty medium; `task_type: [validation, transformation]`; `modality: [csv, json]`; `interface: [terminal, python]`; `skill_type: [library-api-usage, data-cleaning-procedure]`)
Prompt: validate + normalize a frozen `/root/saudi_values.csv` (IBANs with 00/01/99 remainder-1 aliases, mobiles in mixed digit sets, VAT numbers, plate strings in Arabic) by calling the skill's own `scripts/saudi_fields.py` (shape-only, JSON out) and write `/root/saudi_validated.csv` with one row per input + `ok`/`error_key` columns. Output CSV. Verifier: exact `error_key` match per row (mod-97 IBAN; `phone.not_mobile` for 920/800/011; `plate.mixed_script` for mixed-script plates) — deterministic, no network, reuses the repo's tested validators (`scripts/README.md`, `--test` twins). Catches the classic failure of regex-only IBAN validation (scenario S2).

**Deferred / not specced as bench tasks:** food-delivery-safety clinical-style advice (FD1–FD21), events heat/WBGT planning (EV1–EV8), and hadith/Quran MCP lookup (L4, L7) are covered by `tests/agent-scenarios.md` but are poor SkillsBench subjects today — their verifiers need safety-judgment or live MCP endpoints, which would push them into the research-track (live-API verifiers are currently REJECT/RESCOPE without a pinned snapshot per the task-review rubric). They stay in the scenario file, which is itself runnable as a `bench skills eval` target if a future task ever wraps it.

## 5. Run commands (ready to execute after the 9 Codex reviews finish)

```bash
# --- setup (one-time, on this host) ---
curl -LsSf https://astral.sh/uv/install.sh | sh
uv tool install "benchflow>=0.6.2,<0.7"
cd /tmp/skillsbench && uv sync --locked
export OPENAI_API_KEY=…        # for codex-acp runs
export ANTHROPIC_API_KEY=…     # for claude-agent-acp runs
# backend: install Docker OR export MODAL_TOKEN_ID / MODAL_TOKEN_SECRET

# --- validate + oracle-gate each new task (the review pipeline's Stage 1) ---
bench tasks check tasks/saudi-market-entry-riyadh-government
bench eval run --tasks-dir tasks/saudi-market-entry-riyadh-government --agent oracle --sandbox docker
#   ^ must reach reward=1.0 before any agent run counts

# --- skill-efficacy runs (Stage 2; with-skill vs no-skill) ---
bench eval run --tasks-dir tasks/saudi-bnpl-launch-compliance --agent codex-acp \
  --model gpt-6.2-astra --skill-mode with-skill \
  --skills-dir tasks/saudi-bnpl-launch-compliance/environment/skills/
bench eval run --tasks-dir tasks/saudi-bnpl-launch-compliance --agent codex-acp \
  --model gpt-6.2-astra --skill-mode no-skill
#   ^ same pair for each of the other 7 tasks; swap --agent claude-agent-acp --model <bare-id> to compare harnesses

# --- optional cross-harness + dashboard ---
uv run python experiments/scripts/run_benchflow_integration.py --mode oracle --backend docker --concurrency 4
cd experiments/metrics-dashboard && npm run dev   # http://localhost:5173
```

The `muse` CLI cannot be invoked as a benchflow `--agent` without an adapter; the interim path is to run the 9 Codex reviews as-is (above) and re-run the same 8 prompts through `muse exec` directly (see §3) for a qualitative cross-harness comparison, then file the results under `research/reports/` next to the Codex reviews.

## 6. Open blockers before any bench run

1. `uv` + `benchflow>=0.6.2,<0.7` install + `docker` (or Modal creds) + provider keys — none present today (§1).
2. 9 Codex reviews in flight (`research/reports/codex-review-*-2026-11-22.md`, `province-cards-final-2026-11-22.md`, `skill-edits-proposal-2026-11-22.md` are still untracked/dirty per `git status`); task texts above should be re-checked against their final verdicts before freezing `task.md` prompts.
3. `~/.config/muse/settings.json` permission error blocks `muse exec --list-models`; fix perms or run muse without `--model`.
4. No `AGENTS.md` / task-creator authority to actually *contribute* upstream tasks yet — this plan authors local task packages only; submitting them to `benchflow-ai/skillsbench` is a separate human decision (MAINTAINER.md: two approvals + runs audited).

*Sources checked for this plan: `/tmp/skillsbench/README.md`, `AGENTS.md`, `pyproject.toml`, `CONTRIBUTING.md`, `MAINTAINER.md`, `AGENTS.md`/`SKILL.md` (`.agents/skills/skillsbench/`, `.agents/skills/task-review/SKILL.md`), `docs/harnesses/skill-invocation-surfaces.md`, `docs/instruction-guidelines.md`, `docs/unit-test-guidelines.md`, `taxonomy.yaml/md`, `tasks/{offer-letter-generator,travel-planning,court-form-filling,sales-pivot-analysis,sec-financial-report}/task.md`; skill repo `SKILL.md`, `README.md`, `references/{business/marketing.md,business/content-production.md,sectors/fintech.md,compliance/data-protection.md,language/dialects.md,business/best-practices.md}`, `tests/agent-scenarios.md`, `scripts/README.md`, `research/{README.md,coverage-gaps.md,reports/codex-review-ai-agents-chatgpt-ads-2026-11-22.md,reports/codex-review-business-marketing-2026-11-22.md,reports/province-cards-final-2026-11-22.md,reports/skill-edits-proposal-2026-11-22.md}`; `~/.codex/config.toml`, `codex --version`, `muse --version`, `muse exec --help`, `codex exec --help`.*
