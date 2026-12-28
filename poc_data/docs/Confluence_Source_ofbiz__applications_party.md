# Party Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-071 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `applications/party` |
| **Last reviewed** | 2017-02-05 |
| **Source revision** | `628dc8abb1f7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0362, OFBIZ-SRC-0369, OFBIZ-SRC-0383 |

## Purpose

This source profile describes the checked-out `applications/party` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Component descriptor name: `party`.

## Repository evidence

- Tracked files in scope: **160**
- Latest path-specific change: **No functional changes**
- Latest path-specific commit: `628dc8abb1f70825f5d28351ae86577c64beb4a0`

| File type | Count |
|---|---:|
| XML | 70 |
| FTL | 43 |
| GROOVY | 29 |
| JAVA | 11 |
| JSP | 4 |
| JS | 2 |
| CSS | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `config` | `applications/party/config` |
| `data` | `applications/party/data` |
| `documents` | `applications/party/documents` |
| `entitydef` | `applications/party/entitydef` |
| `groovyScripts` | `applications/party/groovyScripts` |
| `minilang` | `applications/party/minilang` |
| `ofbiz-component.xml` | `applications/party/ofbiz-component.xml` |
| `servicedef` | `applications/party/servicedef` |
| `src` | `applications/party/src` |
| `template` | `applications/party/template` |
| `testdef` | `applications/party/testdef` |
| `webapp` | `applications/party/webapp` |

| Asset category | Matching files |
|---|---:|
| JVM source | 40 |
| JavaScript/TypeScript | 2 |
| Tests | 9 |
| UI/templates | 44 |
| XML/configuration | 70 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `628dc8abb1f7` | 2017-02-05 | No functional changes |
| `59656f358119` | 2017-02-01 | No functional changes |
| `c69a046bf7fd` | 2017-01-28 | Fixed: Changed log level always to info in minilang (OFBIZ-6206) Because the log level always is display as FATAL on log, this raise useless log and generate many noise for production site. Generally these logs are present for debugging historical reason |
| `d76abb624f23` | 2017-01-05 | Implemented: Create and use an OWASP PolicyFactory for content sanitization in ContentWorker for Birt Report Builder (OFBIZ-9166) |
| `8fdfe58ff9b4` | 2017-01-05 | Reverts previous commit which contained unexpected changes which were not yet ready to be committed. |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `applications/party` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/applications/party`
- Revision: `628dc8abb1f70825f5d28351ae86577c64beb4a0`
- Generated Jira corpus: `poc_data/jira_tickets.json`
