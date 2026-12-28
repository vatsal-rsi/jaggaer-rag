# Product Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-072 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `applications/product` |
| **Last reviewed** | 2017-02-05 |
| **Source revision** | `628dc8abb1f7` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0362, OFBIZ-SRC-0367, OFBIZ-SRC-0368, OFBIZ-SRC-0369, OFBIZ-SRC-0383 |

## Purpose

This source profile describes the checked-out `applications/product` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Product component This OFBiz component offers a fully utilised store management solution, including management of catalogs, products, price and promotion rules.

## Repository evidence

- Tracked files in scope: **438**
- Latest path-specific change: **No functional changes**
- Latest path-specific commit: `628dc8abb1f70825f5d28351ae86577c64beb4a0`

| File type | Count |
|---|---:|
| XML | 158 |
| FTL | 103 |
| GROOVY | 85 |
| JAVA | 80 |
| JSP | 6 |
| PROPERTIES | 4 |
| MD | 1 |
| XSD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `applications/product/README.md` |
| `config` | `applications/product/config` |
| `data` | `applications/product/data` |
| `documents` | `applications/product/documents` |
| `dtd` | `applications/product/dtd` |
| `entitydef` | `applications/product/entitydef` |
| `groovyScripts` | `applications/product/groovyScripts` |
| `minilang` | `applications/product/minilang` |
| `ofbiz-component.xml` | `applications/product/ofbiz-component.xml` |
| `servicedef` | `applications/product/servicedef` |
| `src` | `applications/product/src` |
| `template` | `applications/product/template` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 165 |
| Tests | 21 |
| UI/templates | 103 |
| XML/configuration | 159 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `628dc8abb1f7` | 2017-02-05 | No functional changes |
| `549ff5935a52` | 2017-02-02 | No functional change, reverts r1781366 |
| `e5b0e219f034` | 2017-02-02 | No functional change, this was reverted in r1781367 |
| `59656f358119` | 2017-02-01 | No functional changes |
| `c69a046bf7fd` | 2017-01-28 | Fixed: Changed log level always to info in minilang (OFBIZ-6206) Because the log level always is display as FATAL on log, this raise useless log and generate many noise for production site. Generally these logs are present for debugging historical reason |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `applications/product` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/applications/product`
- Revision: `628dc8abb1f70825f5d28351ae86577c64beb4a0`
- Generated Jira corpus: `poc_data/jira_tickets.json`
