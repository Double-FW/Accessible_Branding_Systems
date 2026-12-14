---
title: "Reusable brand and communications decision records"
version: "1.0.0"
date: "2026-12-14"
language: "en-GB"
status: "blank_templates_for_local_adoption"
---

# Reusable records

Use these fields in the organisation's existing brief, work item, asset system or research record. They describe information to preserve, not a requirement to deploy a new database or complete every optional field for every minor edit. Scale detail to the decision; keep missing consequential information visible.

An empty field, role name or template state is not evidence that an action, review or approval occurred. Replace placeholders only from actual information. Working records belong in an authorised system; do not commit personal research, performer or customer data here.

## Decision record

Connect a material promise or choice to the person, implementation, evidence and next action. Link the asset and evaluation sections below where relevant. Keep technical, functional and emotional findings separate, even when they inform one decision.

```yaml
decision:
  id: null
  task_or_change_reference: null
  state: "draft"
  scope:
    campaign_or_service: null
    customer_goal_and_context: null
    affected_journey_and_channels: []
    languages_and_access_routes: []
    application_or_asset_versions: []
  promise:
    approved_wording: null
    source_and_version: null
    authority_state: null
    intended_meaning: null
    heritage_or_cultural_meaning: null
    observable_behaviours: []
    possible_contradictions: []
  sources:
    - repository: null
      path: null
      commit_sha: null
      heading: null
      document_status: null
      applicability_and_limits: null
      rights_and_attribution: null
  options_and_tradeoffs: []
  selected_treatment_and_rationale: null
  technical_findings: []
  functional_and_experiential_findings: []
  emotional_and_brand_findings: []
  evidence_references: []
  evidence_state: "insufficient_evidence"
  missing_perspectives_and_conflicting_evidence: []
  known_barriers_and_dependencies: []
  integration:
    existing_tool_or_workflow: null
    change_required: null
    implementation_state: "proposed"
    accountable_human_owner: null
    collaborators: []
  claims:
    exact_proposed_wording: null
    supported_scope_and_limitations: null
    intended_destination: null
  decision:
    outcome: null
    actual_decision_owner: null
    recorded_at: null
    rationale_and_remaining_limits: null
  approval:
    state: "not_requested"
    exact_scope_and_version: null
    actual_approver: null
    recorded_at: null
    evidence_reference: null
  follow_up:
    corrective_actions_and_owners: []
    retest_reference: null
    review_date_or_trigger: null
  data_handling:
    redactions_applied: []
    authorised_evidence_location: null
    retention_schedule_reference: null
    retention_owner: null
    deletion_or_review_date: null
```

Authority state should distinguish approved intent, verified practice, approved future activity and proposal. Do not fill a promise field with a generated value and label it approved. A claim with missing essential evidence remains blocked for the affected publication; independent drafting may continue.

Use the evidence and workflow states in [AGENTS.md](../AGENTS.md). Keep an operational exception separate from a test result. A human decision cannot convert a known barrier into a pass.

## Asset record

Use this for a shared template, identity asset or media item. Approval is scoped to a version and application; reuse may require a new contextual review.

```yaml
asset:
  id: null
  asset_type: null
  version_or_content_hash: null
  source_of_truth: null
  owner: null
  purpose_and_intended_meaning: null
  rights:
    rights_holder_or_source: null
    licence_and_attribution: null
    permitted_uses_and_limits: []
    consent_reference_if_relevant: null
  language_and_script_coverage: []
  semantic_roles_and_supported_contexts: []
  variants_and_access_routes: []
  adaptation_and_failure_behaviour: []
  reusable_description_metadata: null
  contextual_uses:
    - application_channel_and_version: null
      crop_edit_or_translation: null
      surrounding_content_and_function: null
      contextual_alternative: null
      media_cut_language_and_access_assets: []
      player_or_publishing_profile: null
      rendered_evaluation_references: []
      known_limitations: []
      approval_reference_and_scope: null
  dependent_tokens_templates_campaigns_and_services: []
  migration_or_recovery_plan: null
  review_triggers: []
```

Store a controlled reference to consent, not a performer's private details. Caption and description records should identify the exact media cut and language. General asset metadata cannot approve the alternative text or narrative of every use.

## Evaluation record

Use one record per scoped test or research question. Repeat the finding fields or link separate records where a study produces several findings. Preserve the relevant local guide test ID and revision if adapting a test.

```yaml
evaluation:
  id: null
  decision_reference: null
  question_or_claim: null
  method_class: null
  test_id_if_applicable: null
  guide_path_and_revision: null
  procedure_and_adaptations: null
  scope:
    content_or_application_version: null
    task_and_preconditions: null
    technologies_settings_and_states: []
    access_methods_languages_and_contexts: []
    participant_scope_and_recruitment_limits: null
    missing_coverage: []
  expected_outcome_and_decision_conditions: null
  observation_or_participant_report: null
  evidence_reference: null
  evidence_kind: null
  interpretation: null
  technical_result: null
  functional_and_experiential_finding: null
  emotional_and_brand_finding: null
  research_conclusion: null
  contradictory_evidence_and_limits: []
  actual_execution_date_and_reviewer: null
  corrective_action_and_owner: null
  retest_reference: null
```

| Field | Values and interpretation |
| --- | --- |
| Method class | Automated/assisted technical check; manual/rendered or assistive-technology task; expert content/design review; participant research; process/data-governance review |
| Evidence kind | Source guidance, observation, participant report, interpretation, hypothesis or synthetic planning material; record distinct items separately where needed |
| Technical result | Met, not met, not evaluated or not applicable with rationale; leave inapplicable fields empty rather than inventing a pass |
| Research conclusion | Supported, partly supported, not supported, conflicting or insufficient evidence; explain the bounded question and method |
| Emotional finding | Actual voluntary account and interpretation limits; do not infer feelings from clicks or manufacture a response |

A synthetic example can help plan the evaluation; it cannot populate an observation or participant-report field as actual evidence. No study is implied by this blank template.

## Handover

Report what was drafted, implemented or verified, the exact scope, checks actually performed, unresolved barriers, owners and next action. Include actual publication evidence only when authorised publication and verification occurred. Use the existing escalation record in [AGENTS.md](../AGENTS.md) for a material unresolved issue; this document does not introduce a second escalation system.
