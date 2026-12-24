# J.A.C.K. — Architettura target ispirata a OpenJarvis

## 1. Direzione

J.A.C.K. adotta OpenJarvis come riferimento architetturale e metodologico, non come sostituzione del repository. Il progetto mantiene Flutter, FastAPI, SQLite, Keychain, provider esistenti, AI Hub, chat, conversazioni e Knowledge Core.

L'obiettivo è evolvere il prototipo desktop in un assistente personale local-first, modulare, misurabile e con capacità operative sottoposte a consenso esplicito.

## 2. Mappatura delle primitive

| Area | Destinazione J.A.C.K. | Stato iniziale |
|---|---|---|
| Intelligence | catalogo modelli, capability metadata, selezione e routing | provider registry, cataloghi e Cost Guard esistenti |
| Engine | runtime applicativo, orchestrazione, policy e lifecycle | FastAPI, AiOrchestratorService e servizi esistenti |
| Agents | agenti specializzati e workflow dichiarativi | da introdurre dietro interfacce e policy |
| Tools & Memory | tool registry, memoria, retrieval e integrazioni MCP | SQLite, MemoryRepository, conversazioni e Knowledge Core |
| Learning | tracing, benchmark, valutazioni e feedback | da introdurre senza inviare dati sensibili |
| Performance | osservabilità di latenza, token, disponibilità e risorse | da introdurre con metriche aggregate |

## 3. Architettura logica

### Client
jack/ resta l'app Flutter desktop. La UI comunica con il backend tramite i servizi HTTP già presenti. Le schermate esistenti restano il punto d'ingresso per chat, AI Hub, conversazioni e memoria.

### Local Control Plane
backend/ resta il control plane locale: API FastAPI e validazione; configurazione provider e credenziali tramite Keychain; policy di sicurezza e Cost Guard; orchestrazione, timeout e failover; autorizzazione esplicita per ogni futura azione che modifica il sistema.

### Intelligence Layer
Il registry attuale viene evoluto gradualmente in un catalogo con metadati coerenti: provider, modello, modalità locale/remota, costo gratuito verificato, capacità, limiti di contesto, disponibilità e stato di salute. I metadati non garantiscono la disponibilità del piano gratuito: il Cost Guard resta l'autorità finale prima di ogni richiesta.

### Agent Runtime
Gli agenti saranno componenti Python isolati, con input/output tipizzati e strumenti dichiarati. Un agente non riceve accesso generico al filesystem, alla shell o alla rete. Ogni tool dichiara schema, permessi, effetti collaterali e timeout. Le azioni sensibili richiedono approvazione dell'utente.

### Memory & Knowledge
SQLite resta la fonte locale persistente per conversazioni e memorie. Il contratto attuale delle API e la migrazione dello schema sono compatibilità da preservare. Retrieval semantico, embeddings e sincronizzazione non vengono aggiunti finché non esistono valutazioni, policy di privacy e un caso d'uso concreto.

### Observability & Learning
Le tracce registrano metadati tecnici (durata, provider, modello, esito, token quando disponibili) e non contenuti di prompt, risposte, credenziali o dati personali. Le metriche devono essere locali, limitate e disattivabili. I benchmark usano dataset sintetici o esplicitamente forniti.

## 4. Principi non negoziabili

1. Evoluzione incrementale: nessuna riscrittura totale e nessuna rimozione di funzionalità funzionanti.
2. Local-first: backend legato a 127.0.0.1; nessuna esposizione in LAN senza un progetto di sicurezza separato.
3. Privacy by default: prompt e memorie non entrano nei log tecnici.
4. Cost safety: nessun modello a pagamento; nessun fallback premium; Cost Guard prima dell'invio.
5. Credential safety: segreti nel Keychain o in variabili d'ambiente locali; mai in log, repository o database applicativo.
6. Human-in-the-loop: nessun comando sul Mac, automazione o accesso a file senza permesso esplicito.
7. Compatibilità: mantenere i contratti API e i dati SQLite esistenti; nuove API versionate.
8. Testabilità: ogni nuovo servizio ha test unitari; ogni modifica ai contratti ha test API.
9. Dipendenze minimali: preferire standard library e componenti già presenti.
10. Trasparenza: UI e API distinguono funzionalità reali, sperimentali e pianificate.

## 5. Sequenza di implementazione

### Fase A — Baseline e contratti
- Inventario di endpoint, moduli, dipendenze e test.
- Documentazione dei confini tra UI, API, servizi e persistenza.
- Test di regressione per i flussi già implementati.
- Nessuna modifica distruttiva a database o UI.

### Fase B — Intelligence & Engine
- Consolidare il contratto del catalogo modelli.
- Rendere esplicite policy di routing, timeout, retry e failover.
- Centralizzare la verifica Cost Guard e la telemetria tecnica.
- Mantenere provider e preferenze esistenti.

### Fase C — Tools & Memory
- Definire un Tool Protocol tipizzato e un registry.
- Esporre memoria e conversazioni come servizi/strumenti con scope limitato.
- Introdurre retrieval solo dopo benchmark e controlli privacy.

### Fase D — Agents
- Runtime con stato esplicito, limiti di iterazione e budget.
- Agenti read-only iniziali; azioni con effetti collaterali solo con approvazione.
- Nessun accesso arbitrario a shell, processi, filesystem o domotica.

### Fase E — Learning & Performance
- Trace store locale con retention limitata.
- Benchmark ripetibili su modelli locali e provider gratuiti.
- Misure di latenza, throughput e consumo stimato, distinguendo stime e misure.
- Nessun apprendimento automatico sui contenuti personali senza consenso.

### Fase F — UX e integrazione
- Integrare le nuove capacità nelle schermate Flutter esistenti.
- Conservare il design J.A.C.K. e gli stati di caricamento/errore attuali.
- Rendere visibili permessi, provider selezionato, routing e stato delle operazioni.

## 6. Criteri di completamento

Una fase è completata solo quando le funzionalità precedenti continuano a funzionare, i test relativi passano, le nuove API sono documentate, non sono introdotti segreti o costi non autorizzati, i limiti sono dichiarati e le modifiche sono isolate su un branch e sottoposte a review prima del merge.

## 7. Riferimento

OpenJarvis: https://openjarvis.stanford.edu/

Le idee architetturali sono un riferimento concettuale. J.A.C.K. mantiene implementazione, identità visiva, stack e requisiti di sicurezza propri.