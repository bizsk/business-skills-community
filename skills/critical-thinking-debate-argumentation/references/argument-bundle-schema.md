# Evidence-bound argument bundle v1 - JSON schema

The fenced JSON below is the original schema, unchanged. Extract only its JSON payload for programmatic validation if required. The schema describes format, not evidence truth.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.invalid/debate-argumentation/argument-bundle.schema.json",
  "title": "Evidence-bound argument bundle v1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "options",
    "criteria",
    "evidence",
    "arguments",
    "decision"
  ],
  "properties": {
    "schema_version": {
      "const": "1"
    },
    "customer_context": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "problem",
        "scope"
      ],
      "properties": {
        "problem": {
          "type": "string",
          "minLength": 1
        },
        "scope": {
          "type": "string",
          "minLength": 1
        },
        "source_ids": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "assumptions": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        }
      }
    },
    "options": {
      "type": "array",
      "minItems": 2,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "id",
          "label",
          "type"
        ],
        "properties": {
          "id": {
            "type": "string",
            "minLength": 1
          },
          "label": {
            "type": "string",
            "minLength": 1
          },
          "type": {
            "enum": [
              "proposed",
              "alternative",
              "status_quo",
              "hybrid"
            ]
          },
          "description": {
            "type": "string"
          }
        }
      }
    },
    "criteria": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "id",
          "label",
          "priority"
        ],
        "properties": {
          "id": {
            "type": "string",
            "minLength": 1
          },
          "label": {
            "type": "string",
            "minLength": 1
          },
          "priority": {
            "enum": [
              "mandatory",
              "high",
              "medium",
              "low",
              "unknown"
            ]
          },
          "source_ids": {
            "type": "array",
            "items": {
              "type": "string",
              "minLength": 1
            }
          },
          "acceptance_rule": {
            "type": "string"
          }
        }
      }
    },
    "evidence": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "id",
          "claim",
          "origin",
          "status",
          "scope"
        ],
        "properties": {
          "id": {
            "type": "string",
            "minLength": 1
          },
          "claim": {
            "type": "string",
            "minLength": 1
          },
          "origin": {
            "enum": [
              "user",
              "supplied_document",
              "invoked_tool",
              "skill_result",
              "public_source",
              "calculation",
              "unknown"
            ]
          },
          "status": {
            "enum": [
              "independently_verified",
              "supplied_unverified",
              "derived_with_warrant",
              "unknown",
              "conflicting"
            ]
          },
          "scope": {
            "type": "string",
            "minLength": 1
          },
          "source_locator": {
            "type": [
              "string",
              "null"
            ]
          },
          "source_date": {
            "type": [
              "string",
              "null"
            ],
            "pattern": "^\\d{4}-\\d{2}-\\d{2}$"
          },
          "limitations": {
            "type": "string"
          },
          "counterevidence_ids": {
            "type": "array",
            "items": {
              "type": "string",
              "minLength": 1
            }
          }
        }
      }
    },
    "arguments": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "id",
          "option_id",
          "compared_with",
          "criterion_ids",
          "claim",
          "warrant",
          "support_status",
          "evidence_ids",
          "customer_value",
          "counterargument",
          "change_my_mind"
        ],
        "properties": {
          "id": {
            "type": "string",
            "minLength": 1
          },
          "option_id": {
            "type": "string",
            "minLength": 1
          },
          "compared_with": {
            "type": "string",
            "minLength": 1
          },
          "criterion_ids": {
            "type": "array",
            "minItems": 1,
            "items": {
              "type": "string",
              "minLength": 1
            }
          },
          "claim": {
            "type": "string",
            "minLength": 1
          },
          "warrant": {
            "type": "string",
            "minLength": 1
          },
          "support_status": {
            "enum": [
              "verified",
              "conditional",
              "unproven",
              "conflicting"
            ]
          },
          "evidence_ids": {
            "type": "array",
            "items": {
              "type": "string",
              "minLength": 1
            }
          },
          "assumptions": {
            "type": "array",
            "items": {
              "type": "string",
              "minLength": 1
            }
          },
          "qualifiers": {
            "type": "array",
            "items": {
              "type": "string",
              "minLength": 1
            }
          },
          "customer_value": {
            "type": "string",
            "minLength": 1
          },
          "counterargument": {
            "type": "string",
            "minLength": 1
          },
          "change_my_mind": {
            "type": "string",
            "minLength": 1
          }
        }
      }
    },
    "decision": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "outcome",
        "reason",
        "conditions",
        "switching_conditions",
        "unknowns",
        "authority"
      ],
      "properties": {
        "outcome": {
          "enum": [
            "A_preferred",
            "B_preferred",
            "hybrid_preferred",
            "insufficient_evidence"
          ]
        },
        "reason": {
          "type": "string",
          "minLength": 1
        },
        "conditions": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "switching_conditions": {
          "type": "array",
          "minItems": 1,
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "unknowns": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1
          }
        },
        "authority": {
          "const": "advisory"
        }
      }
    }
  }
}
```
