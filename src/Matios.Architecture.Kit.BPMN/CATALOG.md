# BPMN palette inventory

103 shape kinds and 8 connector kinds, each in light and dark themes.

## Event context matrix

| Kind | Context | Trigger |
| --- | --- | --- |
| start-none | start | none |
| start-message | start | message |
| start-timer | start | timer |
| start-conditional | start | conditional |
| start-signal | start | signal |
| start-multiple | start | multiple |
| start-parallel-multiple | start | parallel-multiple |
| event-start-message | event-start | message |
| event-start-timer | event-start | timer |
| event-start-conditional | event-start | conditional |
| event-start-signal | event-start | signal |
| event-start-error | event-start | error |
| event-start-escalation | event-start | escalation |
| event-start-multiple | event-start | multiple |
| event-start-parallel-multiple | event-start | parallel-multiple |
| event-start-noninterrupt-message | event-start-noninterrupt | message |
| event-start-noninterrupt-timer | event-start-noninterrupt | timer |
| event-start-noninterrupt-conditional | event-start-noninterrupt | conditional |
| event-start-noninterrupt-signal | event-start-noninterrupt | signal |
| event-start-noninterrupt-escalation | event-start-noninterrupt | escalation |
| event-start-noninterrupt-multiple | event-start-noninterrupt | multiple |
| event-start-noninterrupt-parallel-multiple | event-start-noninterrupt | parallel-multiple |
| catch-message | catch | message |
| catch-timer | catch | timer |
| catch-conditional | catch | conditional |
| catch-signal | catch | signal |
| catch-link | catch | link |
| catch-multiple | catch | multiple |
| catch-parallel-multiple | catch | parallel-multiple |
| throw-none | throw | none |
| throw-message | throw | message |
| throw-signal | throw | signal |
| throw-escalation | throw | escalation |
| throw-compensation | throw | compensation |
| throw-link | throw | link |
| throw-multiple | throw | multiple |
| boundary-message | boundary | message |
| boundary-timer | boundary | timer |
| boundary-conditional | boundary | conditional |
| boundary-signal | boundary | signal |
| boundary-error | boundary | error |
| boundary-escalation | boundary | escalation |
| boundary-cancel | boundary | cancel |
| boundary-compensation | boundary | compensation |
| boundary-multiple | boundary | multiple |
| boundary-parallel-multiple | boundary | parallel-multiple |
| boundary-noninterrupt-message | boundary-noninterrupt | message |
| boundary-noninterrupt-timer | boundary-noninterrupt | timer |
| boundary-noninterrupt-conditional | boundary-noninterrupt | conditional |
| boundary-noninterrupt-signal | boundary-noninterrupt | signal |
| boundary-noninterrupt-escalation | boundary-noninterrupt | escalation |
| boundary-noninterrupt-multiple | boundary-noninterrupt | multiple |
| boundary-noninterrupt-parallel-multiple | boundary-noninterrupt | parallel-multiple |
| end-none | end | none |
| end-message | end | message |
| end-signal | end | signal |
| end-error | end | error |
| end-escalation | end | escalation |
| end-cancel | end | cancel |
| end-compensation | end | compensation |
| end-multiple | end | multiple |
| end-terminate | end | terminate |

## Activities, participants and artifacts

| Kind | Label |
| --- | --- |
| task | Task |
| user-task | User task |
| service-task | Service task |
| manual-task | Manual task |
| script-task | Script task |
| business-rule-task | Business rule |
| send-task | Send task |
| receive-task | Receive task |
| loop-task | Loop task |
| parallel-task | Parallel instances |
| sequential-task | Sequential instances |
| compensation-task | Compensation handler |
| call-activity | Call activity |
| subprocess | Subprocess |
| expanded-subprocess | Expanded subprocess |
| event-subprocess | Event subprocess |
| transaction | Transaction |
| ad-hoc-subprocess | Ad-hoc subprocess |
| gateway-exclusive | Exclusive |
| gateway-inclusive | Inclusive |
| gateway-parallel | Parallel |
| gateway-complex | Complex |
| gateway-event-based | Event-based |
| gateway-event-exclusive-start | Event instantiation |
| gateway-event-parallel-start | Parallel event instantiation |
| pool | Participant |
| black-box-pool | Participant |
| lane | Responsibility |
| data-object | Data object |
| data-input | Data input |
| data-output | Data output |
| data-collection | Data collection |
| data-store | Data store |
| annotation | Text annotation |
| group | Group |
| choreography-task | Choreography task |
| sub-choreography | Sub-choreography |
| call-choreography | Call choreography |
| conversation | Conversation |
| sub-conversation | Sub-conversation |
| call-conversation | Call conversation |

## Connectors

| Kind | Label |
| --- | --- |
| sequence-flow | Sequence flow |
| conditional-flow | Conditional flow |
| default-flow | Default flow |
| message-flow | Message flow |
| association | Association |
| directed-association | Directed association |
| data-association | Data association |
| conversation-link | Conversation link |
