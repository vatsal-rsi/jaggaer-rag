# Common Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-079 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `framework/common` |
| **Last reviewed** | 2017-02-05 |
| **Source revision** | `628dc8abb1f7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0362, OFBIZ-SRC-0369, OFBIZ-SRC-0383 |

## Purpose

This source profile describes the checked-out `framework/common` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `common`.

## Repository evidence

- Tracked files in scope: **197**
- Latest path-specific change: **No functional changes**
- Latest path-specific commit: `628dc8abb1f70825f5d28351ae86577c64beb4a0`

| File type | Count |
|---|---:|
| XML | 92 |
| FTL | 51 |
| JAVA | 35 |
| GROOVY | 9 |
| PROPERTIES | 6 |
| JS | 2 |
| AUTHENTICATOR | 1 |
| SCRIPTHELPERFACTORY | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `framework/common/config` |
| `data` | `framework/common/data` |
| `documents` | `framework/common/documents` |
| `entitydef` | `framework/common/entitydef` |
| `groovyScripts` | `framework/common/groovyScripts` |
| `minilang` | `framework/common/minilang` |
| `ofbiz-component.xml` | `framework/common/ofbiz-component.xml` |
| `servicedef` | `framework/common/servicedef` |
| `src` | `framework/common/src` |
| `template` | `framework/common/template` |
| `testdef` | `framework/common/testdef` |
| `webcommon` | `framework/common/webcommon` |

| Asset category | Matching files |
|---|---:|
| JVM source | 44 |
| JavaScript/TypeScript | 2 |
| Tests | 13 |
| UI/templates | 51 |
| XML/configuration | 92 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `628dc8abb1f7` | 2017-02-05 | No functional changes |
| `59656f358119` | 2017-02-01 | No functional changes |
| `c69a046bf7fd` | 2017-01-28 | Fixed: Changed log level always to info in minilang (OFBIZ-6206) Because the log level always is display as FATAL on log, this raise useless log and generate many noise for production site. Generally these logs are present for debugging historical reason |
| `cb1da17e6c61` | 2017-01-15 | Improved: Add Geo id support for New Zealand (OFBIZ-9172) |
| `f3c431623791` | 2017-01-09 | Improved: Make xssi prefix configurable (OFBIZ-9169) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `framework/common` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/framework/common`
- Revision: `628dc8abb1f70825f5d28351ae86577c64beb4a0`
- Generated Jira corpus: `poc_data/jira_tickets.json`
