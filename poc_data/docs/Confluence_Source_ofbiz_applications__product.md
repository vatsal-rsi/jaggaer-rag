# Product Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Applications |
| **Page ID** | CONF-SRC-032 |
| **Owner** | Business Applications |
| **Source repository** | `ofbiz-applications` |
| **Source path** | `product` |
| **Last reviewed** | 2026-12-22 |
| **Source revision** | `6b92d837b090` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0126, OFBIZ-SRC-0129, OFBIZ-SRC-0131, OFBIZ-SRC-0133, OFBIZ-SRC-0137, OFBIZ-SRC-0138, OFBIZ-SRC-0140, OFBIZ-SRC-0148 |

## Purpose

This source profile describes the checked-out `product` area in
`poc_data/repos/ofbiz-applications`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Product component This component offers a fully utilised store management solution, including management of catalogs, products, price and promotion rules.

## Repository evidence

- Tracked files in scope: **431**
- Latest path-specific change: **Remove the viewShipmentLabel request**
- Latest path-specific commit: `6b92d837b090a08bc93aa707fdc3f3ec2c5cd2d5`

| File type | Count |
|---|---:|
| GROOVY | 128 |
| XML | 117 |
| FTL | 98 |
| JAVA | 72 |
| ADOC | 7 |
| PROPERTIES | 5 |
| JSP | 2 |
| MD | 1 |
| XSD | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `README.md` | `product/README.md` |
| `config` | `product/config` |
| `data` | `product/data` |
| `dtd` | `product/dtd` |
| `entitydef` | `product/entitydef` |
| `minilang` | `product/minilang` |
| `ofbiz-component.xml` | `product/ofbiz-component.xml` |
| `servicedef` | `product/servicedef` |
| `src` | `product/src` |
| `template` | `product/template` |
| `testdef` | `product/testdef` |
| `webapp` | `product/webapp` |

| Asset category | Matching files |
|---|---:|
| Documentation | 8 |
| JVM source | 200 |
| Tests | 33 |
| UI/templates | 98 |
| XML/configuration | 118 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `6b92d837b090` | 2026-12-22 | Remove the viewShipmentLabel request |
| `23e22acd69ab` | 2026-12-21 | Add catalog thesaurus services and party template email and note services |
| `49e05b7c0e12` | 2026-12-21 | Move the path alias check and the SEO configuration from the framework |
| `7da738f8fd82` | 2026-12-18 | Round the cost calculations half even and guard the task cost against a missing setup time or standard cost |
| `6c6747fd0ea4` | 2026-12-18 | Fix: Maintain accounting qty for all cogs methods (OFBIZ-9500) (#34) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `product` belong to **Business Applications**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-applications`
- Source: `poc_data/repos/ofbiz-applications/product`
- Revision: `6b92d837b090a08bc93aa707fdc3f3ec2c5cd2d5`
- Generated Jira corpus: `poc_data/jira_tickets.json`
