# Order Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Legacy Reference |
| **Page ID** | CONF-SRC-070 |
| **Owner** | Legacy Platform |
| **Source repository** | `ofbiz` |
| **Source path** | `applications/order` |
| **Last reviewed** | 2017-02-07 |
| **Source revision** | `471d8c427374` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0360, OFBIZ-SRC-0389, OFBIZ-SRC-0396 |

## Purpose

This source profile describes the checked-out `applications/order` area in
`poc_data/repos/ofbiz`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: order component This OFBiz component offers a fully utilised component for request, quote, order and requirements management.

## Repository evidence

- Tracked files in scope: **344**
- Latest path-specific change: **Fixed: Cancelled OrderItems are still included in orderGrandTotal. (OFBIZ-9204)**
- Latest path-specific commit: `471d8c427374fef2aa20dc8728fb9bdd359bf004`

| File type | Count |
|---|---:|
| FTL | 121 |
| XML | 104 |
| GROOVY | 70 |
| JAVA | 41 |
| JSP | 4 |
| PROPERTIES | 3 |
| MD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `applications/order/README.md` |
| `config` | `applications/order/config` |
| `data` | `applications/order/data` |
| `documents` | `applications/order/documents` |
| `email` | `applications/order/email` |
| `entitydef` | `applications/order/entitydef` |
| `groovyScripts` | `applications/order/groovyScripts` |
| `minilang` | `applications/order/minilang` |
| `ofbiz-component.xml` | `applications/order/ofbiz-component.xml` |
| `servicedef` | `applications/order/servicedef` |
| `src` | `applications/order/src` |
| `template` | `applications/order/template` |

| Asset category | Matching files |
|---|---:|
| Documentation | 1 |
| JVM source | 111 |
| Tests | 18 |
| UI/templates | 121 |
| XML/configuration | 104 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `471d8c427374` | 2017-02-07 | Fixed: Cancelled OrderItems are still included in orderGrandTotal. (OFBIZ-9204) |
| `dc72e4025b6f` | 2017-01-21 | Fixed: "View Order" throws exception in getReturnableQuantity (OFBIZ-9157) |
| `720caa4625a6` | 2017-01-15 | Fixed: add item to order cause exception (OFBIZ-9167) |
| `51abbf4dc684` | 2017-01-12 | Fixed: Refactor ContentWorkerInterface methods signatures (OFBIZ-9164) |
| `d76abb624f23` | 2017-01-05 | Implemented: Create and use an OWASP PolicyFactory for content sanitization in ContentWorker for Birt Report Builder (OFBIZ-9166) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `applications/order` belong to **Legacy Platform**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz`
- Source: `poc_data/repos/ofbiz/applications/order`
- Revision: `471d8c427374fef2aa20dc8728fb9bdd359bf004`
- Generated Jira corpus: `poc_data/jira_tickets.json`
