# Cloud Marketplaces Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Website |
| **Page ID** | CONF-SRC-055 |
| **Owner** | Web and Community |
| **Source repository** | `ofbiz-site` |
| **Source path** | `cloud-marketplaces.html` |
| **Last reviewed** | 2026-12-15 |
| **Source revision** | `be95842ed0ef` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0281, OFBIZ-SRC-0286, OFBIZ-SRC-0287, OFBIZ-SRC-0291 |

## Purpose

This source profile describes the checked-out `cloud-marketplaces.html` area in
`poc_data/repos/ofbiz-site`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: Apache OFBiz on Cloud Marketplaces: A Guide for Providers

## Repository evidence

- Tracked files in scope: **1**
- Latest path-specific change: **Fixed: Stop calling the container images official on the Cloud Marketplaces page (#77)**
- Latest path-specific commit: `be95842ed0eff17a52ce6daf6340b515e6871b2f`

| File type | Count |
|---|---:|
| HTML | 1 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `cloud-marketplaces.html` | `cloud-marketplaces.html` |

| Asset category | Matching files |
|---|---:|
| UI/templates | 1 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `be95842ed0ef` | 2026-12-15 | Fixed: Stop calling the container images official on the Cloud Marketplaces page (#77) |
| `ef11a4c31627` | 2026-12-04 | Fixed: Menu highlighting for Getting Started and Community, and the broken badge on the demos page (#71) |
| `7cf7a70aa531` | 2026-12-03 | Fixed: Undefined $wiki on the inventory page and stale menu on the cloud marketplaces page (OFBIZ-13906) (#69) |
| `ac873e6fa2e6` | 2026-12-02 | Improved: Add a guide for providers who offer OFBiz on cloud marketplaces (#64) |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `cloud-marketplaces.html` belong to **Web and Community**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-site`
- Source: `poc_data/repos/ofbiz-site/cloud-marketplaces.html`
- Revision: `be95842ed0eff17a52ce6daf6340b515e6871b2f`
- Generated Jira corpus: `poc_data/jira_tickets.json`
