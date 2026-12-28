# Entity Engine — Data Model & Delegator

| Page ID | CONF-OFBIZ-ENT-010 | **Status** | Current (2026) |
| **Jira** | OFBIZ-RAG-101, OFBIZ-RAG-129, OFBIZ-RAG-130 |

## Overview

The entity engine (`framework/entity`) provides the delegator, entity definitions, and persistence helpers used by all components.

## Key artifacts

- `framework/entity/src/docs/asciidoc/entity-engine.adoc`
- Entity maintenance UI: `framework/webtools/widget/EntityScreens.xml` (**OFBIZ-11593** back-link FIXME)

## Delegator usage

Applications and services obtain a `Delegator` to `create`, `store`, `remove`, and query `GenericValue` records. Field types and relations are declared in entity XML.

## POC note

Full business entities (Order, Party) live in `applications/*/entitydef` after `pullAllApplicationsSource.sh` (**OFBIZ-RAG-177**).