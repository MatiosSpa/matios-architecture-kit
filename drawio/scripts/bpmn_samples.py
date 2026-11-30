"""Fictional BPMN examples with explicit scopes and editable relationships."""
from build_uml import tr

TITLES = {
    "order-process": tr("Order process", "Proceso de pedidos", "Processo de pedidos"),
    "approval-lanes": tr("Approval responsibilities", "Responsables de aprobación", "Responsáveis pela aprovação"),
    "collaboration": tr("Participant collaboration", "Colaboración entre participantes", "Colaboração entre participantes"),
    "parallel-fulfillment": tr("Parallel fulfillment", "Preparación en paralelo", "Preparação em paralelo"),
    "inclusive-routing": tr("Inclusive routing", "Rutas inclusivas", "Rotas inclusivas"),
    "event-race": tr("Waiting for an event", "Espera de eventos", "Espera por eventos"),
    "boundary-timeout": tr("Deadlines and reminders", "Plazos y recordatorios", "Prazos e lembretes"),
    "error-recovery": tr("Error recovery", "Recuperación de errores", "Recuperação de erros"),
    "event-subprocess": tr("Event subprocess", "Subproceso de evento", "Subprocesso de evento"),
    "transaction-cancel": tr("Transaction cancellation", "Cancelación de transacción", "Cancelamento de transação"),
    "compensation": tr("Compensation", "Compensación", "Compensação"),
    "data-artifacts": tr("Data and artifacts", "Datos y artefactos", "Dados e artefatos"),
    "loop-multi-instance": tr("Loops and multiple instances", "Bucles e instancias múltiples", "Ciclos e múltiplas instâncias"),
    "subprocesses": tr("Subprocess composition", "Composición de subprocesos", "Composição de subprocessos"),
    "choreography": tr("Order choreography", "Coreografía de pedidos", "Coreografia de pedidos"),
    "conversation": tr("Business conversations", "Conversaciones de negocio", "Conversações de negócio"),
}
VIEWS = {slug: slug if slug in ("collaboration","choreography","conversation") else "process" for slug in TITLES}


def note(g, text, y):
    g.text("legend",text,40,y,920,90,18)


def chain(g, ids, parent="1"):
    for a,b in zip(ids,ids[1:]):
        g.edge(a+"-to-"+b,a,b,parent=parent)


def sample_order(g):
    g.node("start-none","start","",472,170)
    g.node("user-task","review",tr("Review order","Revisar pedido","Revisar pedido"),360,290)
    g.node("gateway-exclusive","choice","",460,500)
    g.node("service-task","accept",tr("Confirm order","Confirmar pedido","Confirmar pedido"),90,720)
    g.node("send-task","reject",tr("Notify rejection","Notificar rechazo","Notificar rejeição"),630,720,role="exception")
    g.node("end-none","accepted",tr("Accepted","Aceptado","Aceito"),202,990)
    g.node("end-none","rejected",tr("Rejected","Rechazado","Rejeitado"),742,990)
    chain(g,["start","review","choice"])
    g.edge("approved","choice","accept",label=tr("approved","aprobado","aprovado"),points=[(230,540)],extra="exitX=0;exitY=0.5;entryX=0.5;entryY=0;")
    g.edge("otherwise","choice","reject","default-flow",tr("otherwise","otro caso","outro caso"),[(770,540)],extra="exitX=1;exitY=0.5;entryX=0.5;entryY=0;")
    chain(g,["accept","accepted"]);chain(g,["reject","rejected"])
    note(g,tr("X selects one route. The slash marks the default route when no condition matches.",
              "X elige una ruta. La barra marca la ruta predeterminada si ninguna condición se cumple.",
              "X escolhe uma rota. A barra marca a rota padrão se nenhuma condição for satisfeita."),1130)


def sample_lanes(g):
    g.node("pool","company",tr("Order management","Gestión de pedidos","Gestão de pedidos"),40,170,920,1010)
    g.node("lane","sales",tr("Sales","Ventas","Vendas"),20,80,440,900,parent="company")
    g.node("lane","finance",tr("Finance","Finanzas","Finanças"),460,80,440,900,parent="company",role="data")
    g.node("start-none","start","",192,110,parent="sales")
    g.node("user-task","submit",tr("Submit request","Enviar solicitud","Enviar solicitação"),80,240,parent="sales")
    g.node("user-task","approve",tr("Approve credit","Aprobar crédito","Aprovar crédito"),80,470,parent="finance",role="data")
    g.node("end-none","finish","",192,760,parent="finance")
    chain(g,["start","submit"],"sales")
    g.edge("handoff","submit","approve",points=[(680,385)],parent="company",extra="exitX=1;exitY=0.5;entryX=0.5;entryY=0;")
    chain(g,["approve","finish"],"finance")
    note(g,tr("Lanes share one participant process. Sequence flow may cross lanes, never pools.",
              "Los carriles comparten un proceso. La secuencia puede cruzar carriles, nunca pools.",
              "Raias compartilham um processo. A sequência pode cruzar raias, nunca pools."),1230)


def sample_collaboration(g):
    g.node("pool","buyer",tr("Buyer","Comprador","Comprador"),40,170,420,990)
    g.node("pool","seller",tr("Seller","Vendedor","Vendedor"),540,170,420,990,role="service")
    for pool in ("buyer","seller"):
        g.node("start-none","start-"+pool,"",182,110,parent=pool)
        g.node("end-none","end-"+pool,"",182,850,parent=pool)
    g.node("send-task","send-order",tr("Send order","Enviar pedido","Enviar pedido"),70,260,parent="buyer")
    g.node("receive-task","receive-order",tr("Receive order","Recibir pedido","Receber pedido"),70,260,parent="seller")
    g.node("receive-task","receive-confirmation",tr("Receive confirmation","Recibir confirmación","Receber confirmação"),70,610,parent="buyer")
    g.node("send-task","send-confirmation",tr("Send confirmation","Enviar confirmación","Enviar confirmação"),70,610,parent="seller")
    chain(g,["start-buyer","send-order","receive-confirmation","end-buyer"],"buyer")
    chain(g,["start-seller","receive-order","send-confirmation","end-seller"],"seller")
    g.edge("order-message","send-order","receive-order","message-flow",tr("order","pedido","pedido"))
    g.edge("confirmation-message","send-confirmation","receive-confirmation","message-flow",tr("confirmation","confirmación","confirmação"))
    note(g,tr("Dashed message flows connect participants. Solid sequence flows stay inside each pool.",
              "Los mensajes discontinuos conectan participantes. La secuencia sólida permanece en cada pool.",
              "Mensagens tracejadas conectam participantes. A sequência contínua permanece em cada pool."),1220)


def sample_split(g, inclusive=False):
    gateway="gateway-inclusive" if inclusive else "gateway-parallel"
    g.node("start-none","start","",472,170)
    g.node(gateway,"split","",460,330)
    g.node("service-task","left-work",tr("Email receipt","Enviar recibo","Enviar recibo") if inclusive else tr("Reserve stock","Reservar inventario","Reservar estoque"),80,550,role="data")
    g.node("service-task","right-work",tr("Send SMS","Enviar SMS","Enviar SMS") if inclusive else tr("Charge payment","Cobrar pago","Cobrar pagamento"),640,550)
    g.node(gateway,"merge","",460,880)
    g.node("end-none","finish","",472,1070)
    chain(g,["start","split"])
    for ident,xx,label in (("left-work",220,"email"),("right-work",780,"SMS")):
        g.edge("split-"+ident,"split",ident,label=label if inclusive else "",points=[(xx,370)],extra=f"exitX={0 if xx<500 else 1};exitY=0.5;entryX=0.5;entryY=0;")
        g.edge(ident+"-merge",ident,"merge",points=[(xx,920)],extra=f"exitX=0.5;exitY=1;entryX={0 if xx<500 else 1};entryY=0.5;")
    chain(g,["merge","finish"])
    note(g,tr("O activates matching routes and waits for those activated. At least one contact channel exists.",
              "O activa las rutas aplicables y espera las activadas. Se requiere al menos un canal de contacto.",
              "O ativa rotas aplicáveis e aguarda as ativadas. É necessário ao menos um canal de contato.") if inclusive else
           tr("+ starts both branches; the matching + waits for both before continuing.",
              "+ inicia ambas ramas; el segundo + espera a las dos antes de continuar.",
              "+ inicia ambos os ramos; o segundo + aguarda os dois antes de continuar."),1190)


def sample_event_race(g):
    g.node("start-none","start","",472,170)
    g.node("gateway-event-based","race","",460,330)
    g.node("catch-message","response",tr("Response","Respuesta","Resposta"),202,560)
    g.node("catch-timer","timeout","PT24H",742,560)
    g.node("service-task","accept",tr("Process response","Procesar respuesta","Processar resposta"),90,800)
    g.node("service-task","expire",tr("Expire request","Vencer solicitud","Expirar solicitação"),630,800,role="exception")
    g.node("end-none","end-response","",202,1060)
    g.node("end-none","end-timeout","",742,1060)
    chain(g,["start","race"])
    for target,xx in (("response",230),("timeout",770)):
        g.edge("wait-"+target,"race",target,points=[(xx,370)],extra=f"exitX={0 if xx<500 else 1};exitY=0.5;entryX=0.5;entryY=0;")
    chain(g,["response","accept","end-response"]);chain(g,["timeout","expire","end-timeout"])
    note(g,tr("The first event wins and cancels the other wait. Outgoing flows have no conditions.",
              "El primer evento gana y cancela la otra espera. Los flujos de salida no llevan condiciones.",
              "O primeiro evento vence e cancela a outra espera. Fluxos de saída não têm condições."),1190)


def sample_boundary(g):
    g.node("start-none","start","",472,170)
    g.node("user-task","review",tr("Review application","Revisar solicitud","Revisar solicitação"),340,350,320,150)
    g.node("boundary-timer","deadline","PT48H",-28,92,parent="review",role="exception")
    g.node("boundary-noninterrupt-timer","reminder","PT24H",292,92,parent="review",role="note")
    g.node("service-task","expire",tr("Close application","Cerrar solicitud","Encerrar solicitação"),40,760,260,role="exception")
    g.node("send-task","remind",tr("Send reminder","Enviar recordatorio","Enviar lembrete"),700,760,260,role="note")
    g.node("end-none","normal-end",tr("Approved","Aprobada","Aprovada"),472,760)
    g.node("end-none","expired-end","",142,1040,role="exception")
    g.node("end-none","reminder-end","",802,1040,role="note")
    chain(g,["start","review","normal-end"])
    g.edge("deadline-route","deadline","expire",points=[(170,470)],extra="exitX=0;exitY=0.5;entryX=0.5;entryY=0;")
    g.edge("reminder-route","reminder","remind",points=[(830,470)],extra="exitX=1;exitY=0.5;entryX=0.5;entryY=0;")
    chain(g,["expire","expired-end"]);chain(g,["remind","reminder-end"])
    note(g,tr("Solid boundary cancels review at 48 h. Dashed boundary sends a 24 h reminder while review continues.",
              "El borde sólido cancela a las 48 h. El discontinuo envía un recordatorio a las 24 h sin cancelar.",
              "A borda contínua cancela em 48 h. A tracejada envia lembrete em 24 h sem cancelar a revisão."),1160)


def sample_error(g):
    g.node("start-none","start","",472,160)
    g.node("expanded-subprocess","payment",tr("Payment processing","Procesamiento del pago","Processamento do pagamento"),80,300,840,570)
    g.node("start-none","inner-start","",80,140,parent="payment")
    g.node("service-task","authorize",tr("Authorize payment","Autorizar pago","Autorizar pagamento"),250,105,parent="payment")
    g.node("gateway-exclusive","result","",350,300,parent="payment")
    g.node("end-none","inner-end","",120,440,parent="payment")
    g.node("end-error","payment-error","PAYMENT_ERROR",650,430,parent="payment",role="exception")
    g.node("boundary-error","catch-error","",812,450,parent="payment",role="exception")
    chain(g,["inner-start","authorize","result"],"payment")
    g.edge("payment-ok","result","inner-end",label="ok",points=[(148,340)],parent="payment",extra="exitX=0;exitY=0.5;entryX=0.5;entryY=0;")
    g.edge("payment-failed","result","payment-error","default-flow",points=[(678,340)],parent="payment",extra="exitX=1;exitY=0.5;entryX=0.5;entryY=0;")
    g.node("service-task","recover",tr("Record failure","Registrar error","Registrar erro"),660,1010,280,role="exception")
    g.node("end-none","success",tr("Paid","Pagado","Pago"),332,1040)
    g.node("end-none","failure","",772,1250,role="exception")
    chain(g,["start","payment","success"])
    g.edge("error-route","catch-error","recover",points=[(955,778),(955,960),(800,960)],extra="exitX=1;exitY=0.5;entryX=0.5;entryY=0;")
    chain(g,["recover","failure"])
    note(g,tr("Error is thrown inside the subprocess and caught on its boundary. The handler uses the outer scope.",
              "El error se lanza dentro del subproceso y se captura en su borde. La recuperación usa el ámbito exterior.",
              "O erro é lançado no subprocesso e capturado na borda. A recuperação usa o escopo externo."),1370)


def sample_event_subprocess(g):
    g.node("pool","process",tr("Order operations","Operación de pedidos","Operação de pedidos"),40,170,920,1030)
    g.node("start-none","main-start","",90,140,parent="process")
    g.node("service-task","process-order",tr("Process order","Procesar pedido","Processar pedido"),320,105,parent="process")
    g.node("end-none","main-end","",760,140,parent="process")
    chain(g,["main-start","process-order","main-end"],"process")
    g.node("event-subprocess","audit-handler",tr("Independent audit handler","Auditoría independiente","Auditoria independente"),40,420,840,530,parent="process",role="note")
    g.node("event-start-noninterrupt-signal","audit-signal",tr("Audit signal","Señal de auditoría","Sinal de auditoria"),80,190,parent="audit-handler",role="note")
    g.node("script-task","audit",tr("Record snapshot","Registrar instantánea","Registrar instantâneo"),280,155,parent="audit-handler",role="note")
    g.node("end-none","audit-end","",680,190,parent="audit-handler",role="note")
    chain(g,["audit-signal","audit","audit-end"],"audit-handler")
    note(g,tr("The signal starts a separate handler while the main process remains active. No flow crosses its boundary.",
              "La señal inicia una atención independiente mientras el proceso está activo. Ningún flujo cruza su borde.",
              "O sinal inicia tratamento independente enquanto o processo está ativo. Nenhum fluxo cruza sua borda."),1260)


def sample_transaction(g):
    g.node("start-none","start","",472,160)
    g.node("transaction","booking",tr("Booking transaction","Transacción de reserva","Transação de reserva"),80,300,840,570)
    g.node("start-none","tx-start","",80,135,parent="booking")
    g.node("service-task","book",tr("Reserve resources","Reservar recursos","Reservar recursos"),250,100,parent="booking")
    g.node("gateway-exclusive","available","",350,290,parent="booking")
    g.node("end-none","tx-end","",120,430,parent="booking")
    g.node("end-cancel","cancel-transaction","",650,430,parent="booking",role="exception")
    g.node("boundary-cancel","cancel-boundary","",812,450,parent="booking",role="exception")
    chain(g,["tx-start","book","available"],"booking")
    g.edge("available-route","available","tx-end",label="ok",points=[(148,330)],parent="booking",extra="exitX=0;exitY=0.5;entryX=0.5;entryY=0;")
    g.edge("cancel-route","available","cancel-transaction","default-flow",points=[(678,330)],parent="booking",extra="exitX=1;exitY=0.5;entryX=0.5;entryY=0;")
    g.node("send-task","notify-cancel",tr("Notify cancellation","Notificar cancelación","Notificar cancelamento"),660,1010,280,role="exception")
    g.node("end-none","confirmed",tr("Committed","Confirmada","Confirmada"),332,1040)
    g.node("end-none","cancelled","",772,1250,role="exception")
    chain(g,["start","booking","confirmed"])
    g.edge("caught-cancel","cancel-boundary","notify-cancel",points=[(955,778),(955,960),(800,960)],extra="exitX=1;exitY=0.5;entryX=0.5;entryY=0;")
    chain(g,["notify-cancel","cancelled"])
    note(g,tr("Double border denotes a transaction. Cancel end triggers its cancel boundary after cancellation handling.",
              "El borde doble indica transacción. Fin de cancelación activa su borde tras atender la cancelación.",
              "A borda dupla indica transação. O fim de cancelamento ativa a borda após tratar o cancelamento."),1370)


def sample_compensation(g):
    g.node("start-none","start","",332,170)
    g.node("service-task","charge",tr("Charge payment","Cobrar pago","Cobrar pagamento"),220,320)
    g.node("boundary-compensation","charge-compensation","",252,92,parent="charge")
    g.node("compensation-task","refund",tr("Refund payment","Reembolsar pago","Reembolsar pagamento"),650,560,300,role="exception")
    g.node("user-task","cancel-order",tr("Accept cancellation","Aceptar cancelación","Aceitar cancelamento"),220,650)
    g.node("throw-compensation","trigger-refund",tr("Compensate charge","Compensar cobro","Compensar cobrança"),332,950)
    g.get("trigger-refund").set("activityRef","charge")
    g.node("end-none","finish","",332,1190)
    chain(g,["start","charge","cancel-order","trigger-refund","finish"])
    g.edge("compensation-handler","charge-compensation","refund","directed-association",points=[(800,440)],extra="exitX=1;exitY=0.5;entryX=0.5;entryY=0;")
    note(g,tr("Compensation undoes completed work. Refund is a handler linked by association, outside normal sequence flow.",
              "La compensación revierte trabajo completado. Reembolso es una acción asociada fuera de la secuencia normal.",
              "A compensação desfaz trabalho concluído. Reembolso é uma ação associada fora da sequência normal."),1310)


def sample_data(g):
    g.node("group","calculation",tr("Pricing rules","Reglas de precio","Regras de preço"),230,320,540,320,role="note")
    g.node("start-none","start","",472,170)
    g.node("business-rule-task","price",tr("Calculate total","Calcular total","Calcular total"),360,420)
    g.node("service-task","persist",tr("Store order","Guardar pedido","Salvar pedido"),360,800,role="data")
    g.node("end-none","finish","",472,1170)
    g.node("data-input","request",tr("Order input","Datos del pedido","Dados do pedido"),80,420)
    g.node("data-output","quote",tr("Price output","Precio calculado","Preço calculado"),840,420)
    g.node("data-collection","lines",tr("Order lines","Líneas del pedido","Itens do pedido"),80,810)
    g.node("data-store","store",tr("Orders","Pedidos","Pedidos"),800,810)
    g.node("annotation","rule-note",tr("Tax and discount rules","Reglas de impuesto y descuento","Regras de imposto e desconto"),660,1000,290,90,role="note")
    chain(g,["start","price","persist","finish"])
    g.edge("input-data","request","price","data-association")
    g.edge("output-data","price","quote","data-association")
    g.edge("line-data","lines","persist","data-association")
    g.edge("stored-data","persist","store","data-association")
    g.edge("rule-comment","price","rule-note","association",points=[(735,650),(960,650),(960,1045)],extra="exitX=1;exitY=1;entryX=1;entryY=0.5;")
    note(g,tr("Dotted data associations carry information, not process tokens. The dashed group adds no execution scope.",
              "Las asociaciones punteadas transportan datos, no control. El grupo discontinuo no crea un ámbito de ejecución.",
              "Associações pontilhadas transportam dados, não controle. O grupo tracejado não cria escopo de execução."),1300)


def sample_loops(g):
    g.node("start-none","start","",472,160)
    for kind,ident,label,y in (("loop-task","retry",tr("Retry validation","Reintentar validación","Repetir validação"),290),
                               ("parallel-task","notify",tr("Notify all recipients","Notificar destinatarios","Notificar destinatários"),540),
                               ("sequential-task","ship",tr("Ship one batch at a time","Enviar un lote a la vez","Enviar um lote por vez"),790),
                               ("call-activity","archive",tr("Call ArchiveOrder","Invocar ArchiveOrder","Invocar ArchiveOrder"),1040)):
        g.node(kind,ident,label,330,y,340,150)
    g.node("end-none","finish","",472,1320)
    chain(g,["start","retry","notify","ship","archive","finish"])
    note(g,tr("Circular arrow: loop. Vertical bars: parallel instances. Horizontal bars: sequential instances. Thick border: call.",
              "Flecha circular: bucle. Barras verticales: instancias paralelas; horizontales: secuenciales. Borde grueso: llamada.",
              "Seta circular: ciclo. Barras verticais: instâncias paralelas; horizontais: sequenciais. Borda grossa: chamada."),1440)


def sample_subprocesses(g):
    g.node("start-none","start","",472,160)
    g.node("subprocess","validate",tr("Validate order","Validar pedido","Validar pedido"),350,290,300,140)
    g.node("expanded-subprocess","prepare",tr("Prepare order","Preparar pedido","Preparar pedido"),70,540,860,340)
    g.node("start-none","prepare-start","",70,160,parent="prepare")
    g.node("manual-task","pack",tr("Pack order","Empacar pedido","Embalar pedido"),280,125,parent="prepare")
    g.node("end-none","prepare-end","",730,160,parent="prepare")
    chain(g,["prepare-start","pack","prepare-end"],"prepare")
    g.node("ad-hoc-subprocess","documents",tr("Prepare documents · ad hoc","Preparar documentos · ad hoc","Preparar documentos · ad hoc"),70,1000,860,340)
    g.node("manual-task","invoice",tr("Check invoice","Revisar factura","Revisar fatura"),80,130,parent="documents")
    g.node("manual-task","label",tr("Print label","Imprimir etiqueta","Imprimir etiqueta"),500,130,parent="documents")
    g.get("documents").set("completionCondition","invoiceReady and labelReady")
    g.node("end-none","finish","",472,1460)
    chain(g,["start","validate","prepare","documents","finish"])
    note(g,tr("+ hides subprocess detail. Expanded scopes have their own flow. Ad-hoc work finishes when both documents are ready.",
              "+ oculta el detalle. Los ámbitos expandidos tienen flujo propio. El trabajo ad hoc termina con ambos documentos listos.",
              "+ oculta detalhes. Escopos expandidos têm fluxo próprio. O trabalho ad hoc termina com ambos os documentos prontos."),1580)


def sample_choreography(g):
    g.node("start-none","start","",472,170)
    g.node("choreography-task","request",tr("Submit order","Solicitar pedido","Solicitar pedido"),300,330,400,210,
           participants=(tr("Buyer","Comprador","Comprador"),tr("Seller","Vendedor","Vendedor")))
    g.node("choreography-task","confirmation",tr("Confirm order","Confirmar pedido","Confirmar pedido"),300,710,400,210,
           participants=(tr("Seller","Vendedor","Vendedor"),tr("Buyer","Comprador","Comprador")))
    g.node("end-none","finish","",472,1110)
    chain(g,["start","request","confirmation","finish"])
    note(g,tr("Each task is a participant interaction. The unshaded band initiates; the shaded band responds.",
              "Cada tarea es una interacción. La banda sin sombreado inicia; la banda sombreada responde.",
              "Cada tarefa é uma interação. A faixa sem sombreado inicia; a faixa sombreada responde."),1240)


def sample_conversation(g):
    g.node("black-box-pool","buyer",tr("Buyer","Comprador","Comprador"),50,180,340,100)
    g.node("black-box-pool","seller",tr("Seller","Vendedor","Vendedor"),610,180,340,100,role="service")
    g.node("conversation","order-talk",tr("Order agreement","Acuerdo del pedido","Acordo do pedido"),345,430,310,170)
    g.node("sub-conversation","delivery-talk",tr("Delivery coordination","Coordinar entrega","Coordenar entrega"),345,800,310,170)
    g.node("black-box-pool","carrier",tr("Carrier","Transportista","Transportadora"),330,1180,340,100,role="infrastructure")
    for ident,source,target,points in (("buyer-order","buyer","order-talk",None),
                                       ("seller-order","seller","order-talk",None),
                                       ("seller-delivery","seller","delivery-talk",[(870,885)]),
                                       ("carrier-delivery","carrier","delivery-talk",None)):
        g.edge(ident,source,target,"conversation-link",points=points)
    note(g,tr("Hexagons group message exchanges. Double lines connect participants; + denotes a sub-conversation.",
              "Los hexágonos agrupan mensajes. Las líneas dobles conectan participantes; + indica una subconversación.",
              "Hexágonos agrupam mensagens. Linhas duplas conectam participantes; + indica uma subconversação."),1370)


BUILDERS = dict(zip(TITLES, (sample_order,sample_lanes,sample_collaboration,sample_split,
                            lambda g:sample_split(g,True),sample_event_race,sample_boundary,sample_error,
                            sample_event_subprocess,sample_transaction,sample_compensation,sample_data,
                            sample_loops,sample_subprocesses,sample_choreography,sample_conversation)))
