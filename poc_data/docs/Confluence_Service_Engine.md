# Service Engine — Dispatch, SECA, and Jobs

| Page ID | CONF-OFBIZ-SVC-011 | **Jira** | OFBIZ-RAG-131, OFBIZ-RAG-132, OFBIZ-RAG-114 |

## Service invocation

`framework/service` dispatches synchronous and asynchronous services defined in `servicedef` XML (per component). Implementations may be Java, Groovy, Minilang (legacy), or remote.

## SECA / ECA

- **SECA** — service event-condition-action rules
- **ECA** — entity event rules (`framework/entityext`)

## Job scheduler

`JobPoller` (**OFBIZ-13686**, **OFBIZ-RAG-114**) manages background jobs; shutdown waits briefly for in-flight work.

## Related docs

`framework/service` module AsciiDoc (where present in tree).