# Datamodel Source Profile

| Field | Value |
|---|---|
| **Space** | OFBiz Applications |
| **Page ID** | CONF-SRC-026 |
| **Owner** | Business Applications |
| **Source repository** | `ofbiz-applications` |
| **Source path** | `datamodel` |
| **Last reviewed** | 2026-12-21 |
| **Source revision** | `c0084f8ee2fd` |
| **Status** | Current for the checked-out source snapshot |
| **Related Jira** | OFBIZ-SRC-0132, OFBIZ-SRC-0156, OFBIZ-SRC-0185, OFBIZ-SRC-0215 |

## Purpose

This source profile describes the checked-out `datamodel` area in
`poc_data/repos/ofbiz-applications`. It is an inventory and navigation aid for engineering,
support, and RAG retrieval; the repository remains the implementation source of
truth.

Source description: //// Licensed to the Apache Software Foundation (ASF) under one or more contributor license agreements. See the NOTICE file distributed with this work for additional information regarding copyright ownership. The ASF licenses this file to you under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at

## Repository evidence

- Tracked files in scope: **38**
- Latest path-specific change: **Remove the common-js webapp, certificate import and multi-site fields now in the framework**
- Latest path-specific commit: `c0084f8ee2fd0c05dfb4d344b80c868503e87ebf`

| File type | Count |
|---|---:|
| XML | 36 |
| ADOC | 2 |

## Implementation surfaces

The following are the first tracked files or child areas at this boundary.

| Surface | Repository path |
|---|---|
| `DATAMODEL_CHANGES.adoc` | `datamodel/DATAMODEL_CHANGES.adoc` |
| `README.adoc` | `datamodel/README.adoc` |
| `data` | `datamodel/data` |
| `entitydef` | `datamodel/entitydef` |
| `ofbiz-component.xml` | `datamodel/ofbiz-component.xml` |

| Asset category | Matching files |
|---|---:|
| Documentation | 2 |
| XML/configuration | 36 |

## Change history

| Commit | Date | Change |
|---|---|---|
| `c0084f8ee2fd` | 2026-12-21 | Remove the common-js webapp, certificate import and multi-site fields now in the framework |
| `3a5acf4af774` | 2026-12-15 | Key email address verifications by party and contact mech |
| `ce0fd8f06710` | 2026-11-27 | Make party email address verification work end to end |
| `6afd93891b7a` | 2026-11-20 | Render the content seed templates from FreeMarker files |
| `9e1e24f3b1a0` | 2026-11-18 | Move the ecommerce plugin data out of the applications |

## Engineering guidance

1. Read the local README or component descriptor first when one is present.
2. Trace services, entities, screens, templates, and tests from the paths listed
   above rather than assuming contracts from this summary.
3. Review the recent commits and related Jira items before modifying behavior.
4. Run the owning repository's focused checks for this path, then its standard
   build or verification task before merging.

## Ownership boundary

Changes under `datamodel` belong to **Business Applications**. Cross-repository behavior must
also be checked against the split `ofbiz-framework`, `ofbiz-applications`,
`ofbiz-plugins`, `ofbiz-site`, and `ofbiz-tools` repositories. The legacy
`ofbiz` checkout is retained as historical evidence and should not override the
newer split repositories when both contain the same area.

## References

- Repository: `poc_data/repos/ofbiz-applications`
- Source: `poc_data/repos/ofbiz-applications/datamodel`
- Revision: `c0084f8ee2fd0c05dfb4d344b80c868503e87ebf`
- Generated Jira corpus: `poc_data/jira_tickets.json`
