# Minilang Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Framework |
| **Page ID** | CONF-SRC-006 |
| **Owner** | Platform Engineering |
| **Source repository** | `ofbiz-framework` |
| **Source path** | `framework/minilang` |
| **Last reviewed** | 2026-12-24 |
| **Source revision** | `64cb96492bc7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0002, OFBIZ-SRC-0105 |

## Purpose

This source profile describes the checked-out `framework/minilang` area in
`poc_data/repos/ofbiz-framework`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `minilang`.

## Repository evidence

- Tracked files in scope: **136**
- Latest path-specific change: **Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935)**
- Latest path-specific commit: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`

| File type | Count |
|---|---:|
| JAVA | 125 |
| XML | 5 |
| ADOC | 1 |
| CONDITIONALFACTORY | 1 |
| METHODOPERATION$FACTORY | 1 |
| PROPERTIES | 1 |
| XSD | 1 |
| XSLT | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/minilang/config` |
| `dtd` | `framework/minilang/dtd` |
| `ofbiz-component.xml` | `framework/minilang/ofbiz-component.xml` |
| `src` | `framework/minilang/src` |
| `testdef` | `framework/minilang/testdef` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 125 |
| Tests | 2 |
| XML/configuration | 6 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `64cb96492bc7` | 2026-12-24 | Improved: Add Korean (ko) translations to UI and entity labels (OFBIZ-13952) (#2935) |
| `08b8ed8e4d28` | 2026-11-26 | Point the minilang test suite at its renamed file |
| `72e6b8708baa` | 2026-11-22 | Add an after-commit cache invalidation bus |
| `b7c2a7e3ae64` | 2026-11-15 | Run UtilCache on Caffeine and declare caches in components |
| `87239a9df00b` | 2026-10-30 | Remove this-escape warnings in the minilang simple-map operations |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/minilang` belong to **Platform Engineering**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-framework`
- Source: `poc_data/repos/ofbiz-framework/framework/minilang`
- Revision: `64cb96492bc7ed13de3b014cf0e66f58cdfc1616`
- Generated Jira corpus: `poc_data/jira_tickets.json`
