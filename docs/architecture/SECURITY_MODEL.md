# J.A.C.K. — Modello di sicurezza e permessi

## Obiettivo

Definire il perimetro di sicurezza prima di introdurre agenti e strumenti capaci di agire sul dispositivo. Il backend resta locale e non concede privilegi impliciti ai modelli.

## Classi di capacità

| Classe | Esempi | Regola |
|---|---|---|
| L0 — inferenza | chat, riassunto, classificazione | consentita secondo provider e Cost Guard |
| L1 — lettura applicativa | consultare memorie e conversazioni autorizzate | scope limitato all'utente e al contesto richiesto |
| L2 — lettura risorse locali | leggere file selezionati dall'utente | richiede selezione/permesso esplicito |
| L3 — scrittura applicativa | creare o modificare una nota o un task | anteprima e conferma prima della scrittura |
| L4 — sistema | shell, processi, impostazioni, automazioni, domotica | disabilitata per impostazione predefinita; consenso specifico e audit obbligatori |

## Regole per i tool

Ogni tool futuro deve dichiarare identificatore e versione, schema input/output, classe di rischio e permessi richiesti, effetti collaterali, timeout e limiti di dimensione, politica di approvazione, errori strutturati e comportamento in caso di timeout.

I modelli possono proporre una chiamata a un tool, ma non possono concedersi permessi, modificare policy o aggirare l'approvazione.

## Dati e segreti

- Non registrare prompt, risposte, contenuti delle memorie o credenziali nelle tracce tecniche.
- Non includere segreti nei messaggi di errore.
- Mantenere le credenziali nel Keychain macOS o in variabili d'ambiente locali.
- Non aggiungere telemetria cloud o sincronizzazione automatica.
- Le tracce locali devono avere retention limitata e cancellazione esplicita.

## Costi e provider

- Cost Guard deve essere eseguito prima di ogni richiesta remota.
- Un errore, una quota esaurita o un timeout non autorizzano un fallback a pagamento.
- Il routing deve rispettare provider e modelli abilitati dall'utente.
- Non effettuare acquisti, upgrade o attivazioni automatiche.

## Stato iniziale

Queste regole definiscono il contratto per le fasi successive. Non dichiarano implementati agenti, MCP, accesso al filesystem, shell, wake word o automazione del Mac.