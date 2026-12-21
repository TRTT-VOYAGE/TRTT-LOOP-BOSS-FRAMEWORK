# Spider Web Integration Contract

**Owner:** TRTT-VOYAGE/TRTT-Spider-Web-Framework  
**Role:** Integration Contract Steward  
**Parent authorization:** TRTT-GUP-SPIDER-WEB-MASTER-001 · TheRules PR #238  
**Contract schema:** `schemas/hub-integration-contract.schema.json`  
**Example:** `examples/hub-integration.contract.example.json`

## Purpose

Define a small, repository-neutral envelope for documenting how one TRTT Voyage hub relates to another. This repository owns the contract format and its validation fixtures; it does not own the canonical public repository registry, GUP planning, or any hub's application runtime.

## Relationship types

- `portfolio_navigation`: a public link or directory listing only.
- `contract_only`: a documented interface proposal with no live data exchange.
- `runtime_integration`: use only when separate, current runtime evidence demonstrates an actual integration.

Never infer a technical dependency from a README link, registry edge, diagram, proposed contract, or open PR.

## Required boundary declarations

Every contract must state whether runtime dependency, data exchange, and execution are enabled. The example deliberately sets all three to `false`. A contract-only or portfolio-navigation record must not claim live execution or data exchange.

## Evidence

Use explicit evidence states: `NOT_TESTED`, `NOT_VERIFIED`, `PASS`, `FAIL`, or `BLOCKED`. A `PASS` applies only to the exact cited check and input; it does not imply production readiness. Keep source references public and specific. Do not include tokens, private repository metadata, customer data, or credentials.

## Validation

The repository workflow checks JSON syntax and runs the standard-library contract fixture tests. These checks verify the local schema/example structure only. They do not prove external repository identity, API connectivity, runtime data flow, deployment, or operational health.

## Change policy

- Keep one repository and one focused task per Child PR.
- Do not add credentials, network clients, workflow dispatch, or execution behavior here.
- Changes to relationship semantics or safety boundaries require review against TheRules and the parent GUP authorization.
- No licence is assigned by this contract; repository licence metadata remains unverified until the Owner selects and publishes one.
