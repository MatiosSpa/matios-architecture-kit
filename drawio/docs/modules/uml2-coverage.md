# UML2 diagram coverage

The expansion targets all 14 UML diagram families, with 16 authored scenarios.
Every scenario is native and editable in EN, ES and PT, in light and dark themes.
This is a notation kit based on UML 2.5.1, not a complete UML semantic engine.

| Family | Scenario | Notation demonstrated |
| --- | --- | --- |
| Class | class | Classes, interface, compartments, composition, realization |
| Object | object | Underlined instance specifications, slots and links |
| Composite structure | composite-structure | Structured classifier, typed parts, boundary ports and delegation |
| Component | component | Components, provided interface, port and dependency |
| Package | package | Packages and imports |
| Deployment | deployment | Devices, deployed artifacts and communication path |
| Profile | profile | Stereotype, metaclass, extension, profile application and tagged value |
| Use case | use-case | Actor, system boundary, include and extend |
| Activity | activity | Decision, fork, join, actions and final node |
| State machine | state; composite-state | Transitions, nested regions, history and completion |
| Sequence | sequence; sequence-fragments | Calls/replies, combined fragments, guards and operands |
| Communication | communication | Participants, links, direction and numbered messages |
| Timing | timing | State changes along a time axis and duration constraint |
| Interaction overview | interaction-overview | Interaction uses, decision/merge and control flow |

The advanced sequence scenario composes `loop` and `alt`. The palette additionally
provides `opt`, `par`, `break` and `critical` frames. Frames and operand separators
remain editable drawing elements; execution rules are not evaluated. State
additions include shallow/deep history, junction, entry/exit points and terminate.

| Operator / symbol | Intended use |
| --- | --- |
| alt | Select one guarded operand; use an else operand for the fallback |
| opt | Execute the single operand when its guard is true |
| loop | Repeat an operand under its iteration bounds or guard |
| par | Allow operand executions to interleave while preserving their own ordering |
| break | Replace the enclosing interaction remainder when the guard is true |
| critical | Protect the enclosed region against interleaving on covered lifelines |
| H / H* | Restore the last direct substate / nested state configuration |
| Junction | Join or branch transition paths; add guards where needed |
| Entry / exit point | Mark a composite-state boundary connection |
| Terminate | Terminate the enclosing state-machine execution |

The composite-state example includes a default transition from H for the case
where no prior state configuration is available. Entry/exit symbols are intended
for placement on a composite-state boundary. A region is a transparent native
group; place it inside the composite state and add a dashed separator when
composing multiple orthogonal regions.

## Editing conventions

- Connect relationships to semantic parent shapes or ports; badges and text are
  non-connectable children. Move the parent to keep its contents together.
- Object names are underlined; classifier parts and communication participants
  are typed roles. Keep these distinctions when editing labels.
- Timing traces are native polylines with explicit waypoints; their geometry
  represents state changes. Time increases to the right.
- Extension arrows point from the stereotype toward the metaclass and have a
  filled triangle. Generalization triangles remain hollow.
- A profile application targets the profile. Stereotype application and tagged
  values are annotations, not generated code or a validated model.
- Combined-fragment guards and operand dividers belong to their frame. Position
  messages on lifelines; nested frames do not automatically arrange messages.

## Boundaries

Coverage means authored notation and examples for each family. It does not mean
every UML metaclass or optional notation is implemented. There is no XMI import,
model validation, simulation, OCL evaluation or code generation. Examples are
fictional teaching diagrams. Interactive Desktop/web acceptance remains a
separate checklist in [validation](uml2-validation.md).

## Primary references

- [OMG UML 2.5.1](https://www.omg.org/spec/UML/2.5.1), especially structured
  classifiers, state machines, interactions and profiles.
- [draw.io UML overview](https://www.drawio.com/docs/diagram-types/uml/)
- [draw.io communication notation](https://www.drawio.com/docs/diagram-types/uml/communication-diagrams/)
- [draw.io timing notation](https://www.drawio.com/docs/diagram-types/uml/timing-diagrams/)
- [draw.io sequence notation](https://www.drawio.com/docs/diagram-types/uml/sequence-diagrams/)
