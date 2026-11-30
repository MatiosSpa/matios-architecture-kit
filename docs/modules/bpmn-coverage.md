# BPMN coverage and modeling guide

MATIOS BPMN is a native drawing kit based on BPMN 2.0.2. The delivery covers
process, collaboration, choreography and conversation views, with 16 fictional
scenarios in EN/ES/PT and light/dark themes. MATIOS Signature accents supplement
the standard outlines and markers; color never determines execution semantics.

## Delivered coverage

| Scenario | View | Coverage |
| --- | --- | --- |
| order-process | Process | Start/end, user/service tasks, exclusive decision, default path |
| approval-lanes | Process | Participant pool, two lanes, responsibility handoff |
| collaboration | Collaboration | Separate participant processes and message flows |
| parallel-fulfillment | Process | Parallel split and synchronization |
| inclusive-routing | Process | Conditional branches and inclusive synchronization |
| event-race | Process | Exclusive event-based gateway, message/timer race |
| boundary-timeout | Process | Interrupting and non-interrupting boundary timers |
| error-recovery | Process | Expanded subprocess, error end and boundary error |
| event-subprocess | Process | Independent event subprocess and non-interrupting signal start |
| transaction-cancel | Process | Double-border transaction, cancel end/boundary |
| compensation | Process | Completed activity, compensation catch/throw and handler association |
| data-artifacts | Process | Data input/output, collection, store, annotation and group |
| loop-multi-instance | Process | Loop, sequential/parallel instances and call activity |
| subprocesses | Process | Collapsed, expanded and ad-hoc subprocess notation |
| choreography | Choreography | Initiating/responding participant bands and task order |
| conversation | Conversation | Participant pools, conversations and double-line links |

## Palette scope

The inventory includes untyped, user, service, manual, script, business-rule,
send and receive tasks; call activities; subprocess variants; activity markers;
exclusive, inclusive, parallel, complex and event-based gateways; participants,
lanes, data/artifacts; choreography and conversation variants. Events are defined
by context: start, event-subprocess start, intermediate catch/throw, boundary and
end. Only supported context/trigger combinations are generated. Marker fill,
ring count and dashed boundaries preserve catching/throwing and interruption
distinctions. Cancel events belong to transactions; compensation boundary events
connect to handlers through associations, not sequence flow.

Sequence flow stays inside its process scope. Message flow crosses participant
boundaries. Data associations do not carry process tokens. Event subprocesses
have no incoming or outgoing sequence flow at their container boundary.
Non-interrupting boundaries preserve the activity's normal route. A default flow
is marked by a slash at its source; a conditional flow uses a hollow diamond.

## Editing

Open the native DRAWIO file or its identical XML in diagrams.net. Labels and
markers are native child cells; connect arrows to the semantic parent shape.
Boundary events are children overlapping their attached activity. Move the
activity to retain attachment; resize and reposition children deliberately.
Waypoints can be added to every relationship. Conversation links are native
double lines, with no arrowheads. Participants and lanes are native containers.

The `architecture.xml` files contain Draw.io geometry, not BPMN execution XML.
There is no workflow engine, BPMN DI interchange, simulation or deployment to a
process server. Coverage is for a drawing kit, not certification of the complete
BPMN metamodel. Interactive editor acceptance is recorded separately.

## Primary references

- [OMG BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2)
- [Normative specification](https://www.omg.org/spec/BPMN/2.0.2/PDF), event tables
  10.84–10.93, activities, gateways, collaboration and choreography chapters.
- [draw.io BPMN notation](https://www.drawio.com/docs/diagram-types/bpmn-2-0/)

Examples, native geometry and explanatory text are authored for this kit.
Third-party diagrams and specification text are not bundled.
