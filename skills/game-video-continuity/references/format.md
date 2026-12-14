# Continuity manifest

Use Python 3.10+ with the standard library. The checker reads a local JSON plan. Use unique keys. See [the complete example](sequence.json).

- `entry` names the first shot. Each shot may represent a game event, cutscene, still or video beat.
- `references` maps versioned IDs to their visual roles. The checker verifies cited IDs. It does not load or inspect the underlying media.
- `states` holds full world snapshots. Use the same nonempty set of fields in every snapshot. Use strings for values. Give each unique prop one field whose value is its owner or location. Track world facts even when outside the crop.
- Each shot names its `start` and `end` states, a nonempty `action`, the `refs` to attach, the exact fields that change in `changes`, and an array of successor IDs in `next`. Use an empty successor array for an endpoint.
- For deliberate time jumps, changes of set or a neutral axis reset, include an explicit transition shot with the appropriate changes and a visible reason. A cut between two consecutive shots must match on all tracked fields.
- Run `python3 scripts/check_sequence.py references/sequence.json --brief lift` from the skill directory. Substitute your own filename and shot ID. Exit 0 means all declared connections match, all shots are reachable and all changes are declared. Exit 1 indicates mismatches. Exit 2 indicates invalid input.

The tool compares supplied metadata. It does not detect undeclared actions in footage, validate physical plausibility, infer identity, evaluate audio, enforce story endings or prove that a model used a reference. Review those separately.
