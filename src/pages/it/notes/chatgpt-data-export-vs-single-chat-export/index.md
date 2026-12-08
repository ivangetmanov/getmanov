---
layout: ../../../../layouts/ArticleLayout.astro
title: "Esportazione dei dati di ChatGPT o di una singola chat: che differenza c’è?"
description: "Confronta l’esportazione dei dati dell’account ChatGPT con il salvataggio di una singola conversazione in un file locale, tramite link condiviso, PDF o TXT."
canonical: "/it/notes/chatgpt-data-export-vs-single-chat-export/"
datePublished: "2026-08-28"
dateModified: "2026-12-06"
locale: it
sourceModified: "2026-12-06"
faq:
  - question: "L’esportazione dei dati di ChatGPT equivale a esportare una singola conversazione?"
    answer: "No. L’esportazione dei dati riguarda l’intero account. L’esportazione di una singola chat serve a conservare una conversazione specifica in un formato pratico."
  - question: "Un link condiviso di ChatGPT è un’esportazione locale?"
    answer: "No. Un link condiviso è un URL che consente di visualizzare il contenuto condiviso. Non è un file locale riutilizzabile."
---

# Esportazione dei dati di ChatGPT o di una singola chat: che differenza c’è?

## In breve

Usa l’**esportazione dei dati di ChatGPT** quando ti serve una copia più ampia dei dati disponibili sul tuo account. Scegli l’**esportazione di una singola chat** se vuoi conservare subito una conversazione specifica. Sono metodi adatti a esigenze diverse: l’esportazione ufficiale arriva come archivio ZIP e può richiedere tempo; una chat attiva, invece, può essere salvata subito in TXT o PDF oppure copiata manualmente.

| Metodo | Ambito | Ideale per | Risultato | Dovrai ritrovare la chat in seguito? |
| --- | --- | --- | --- | --- |
| Esportazione ufficiale dei dati | Intero account | Backup e archivio | ZIP con il visualizzatore `index.html` per cercare le conversazioni, file JSON delle conversazioni e altri dati dell’account | Di solito sì |
| Link condiviso | Una conversazione condivisa | Far visualizzare la chat a un’altra persona | URL | No, ma non è un file locale |
| PDF | Una conversazione attiva | Archivio leggibile o condivisione | PDF | No |
| Esportazione TXT locale | Una conversazione attiva | Ricerca, modifica e riutilizzo | TXT | No |

OpenAI descrive l’esportazione dei dati come una richiesta dei dati disponibili dell’account, da effettuare nelle Impostazioni o tramite il Portale della privacy. L’esportazione dalle Impostazioni è disponibile se hai effettuato l’accesso con un account Free, Go, Plus o Pro, oppure con uno spazio di lavoro Edu idoneo. Non è disponibile dalle Impostazioni negli spazi di lavoro Business, Enterprise e Healthcare. Per Edu, l’idoneità dipende dal ruolo, dalle impostazioni dello spazio di lavoro e dalla configurazione della residenza dei dati. Se usi un account gestito da un’organizzazione, chiedi al responsabile dello spazio di lavoro come accedere ai tuoi dati.

Lo ZIP scaricato include il visualizzatore dell’esportazione (`index.html`), che permette di cercare le conversazioni, visualizzare file in anteprima e leggere spiegazioni sui dati esportati. OpenAI afferma che il visualizzatore elabora i file localmente nel browser senza caricarli e che i file originali restano invariati. L’archivio contiene anche i dati delle conversazioni in JSON e altri dati dell’account che possono essere in CSV o in altri formati. Le esportazioni meno recenti potrebbero contenere `chat.html` al posto del visualizzatore. La preparazione dell’esportazione può richiedere fino a sette giorni. Se l’hai richiesta dalle Impostazioni di ChatGPT, il link scade 24 ore dopo la ricezione; per le richieste tramite il Portale della privacy, segui la scadenza indicata nella notifica. È una richiesta per l’intero account, non un selettore per una singola conversazione. [Leggi le istruzioni aggiornate di OpenAI sull’esportazione dei dati](https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data).

## Quando conviene l’esportazione ufficiale dei dati

Scegli l’esportazione ufficiale se vuoi un archivio ampio dell’account, devi presentare una richiesta sulla privacy o ti serve una copia che includa più conversazioni. Non è pensata per scaricare rapidamente una singola chat.

Se ti serve una sola conversazione dall’archivio, scarica lo ZIP e poi cercala o filtrala con uno script o un convertitore in grado di leggere l’esportazione. È un passaggio distinto dalla procedura di richiesta di OpenAI. Gli strumenti di terze parti non elaborano tutti i file allo stesso modo: controlla le relative informative sulla privacy e verifica il risultato. I metodi di conversione esaminati nella ricerca di dicembre non sono stati sottoposti a un confronto indipendente.

## Trasferire un’esportazione a un altro account ChatGPT

OpenAI documenta una procedura di trasferimento limitata: esporta i dati da un account personale o da uno spazio di lavoro Edu idoneo, poi carica il file JSON della conversazione in un nuovo account personale per usarlo come riferimento in una nuova chat. Un archivio più grande può contenere diversi file JSON numerati, caricabili separatamente. Puoi anche dividere un file JSON grande o ridurlo alle conversazioni che ti servono. Questa procedura non ricrea le singole conversazioni originali né la barra laterale. Inoltre, non ripristina impostazioni, memoria, GPT, file, abbonamenti o accesso allo spazio di lavoro. Considerala una copia di riferimento, non una migrazione completa dell’account. [Leggi le istruzioni di trasferimento di OpenAI](https://help.openai.com/en/articles/9106926-transfer-exported-conversations-between-chatgpt-accounts).

## Se non trovi una conversazione

Verifica di usare l’account e lo spazio di lavoro corretti, poi cerca la conversazione o controlla le chat archiviate. Le conversazioni archiviate restano consultabili e possono essere rimosse dall’archivio. Secondo OpenAI, le chat eliminate non possono essere ripristinate tramite ChatGPT o il Supporto. L’esportazione dell’account, quindi, non recupera una chat eliminata prima dell’esportazione. [Leggi le indicazioni aggiornate di OpenAI su archiviazione ed eliminazione](https://help.openai.com/en/articles/8809935-deleting-and-archiving-chats-in-chatgpt).

## Quando conviene esportare una singola chat

Scegli un metodo per la singola chat se hai una conversazione utile aperta e vuoi conservarla senza dover estrarre un archivio dell’account e cercarla al suo interno.

| Obiettivo | Metodo adatto |
| --- | --- |
| Mostrare una conversazione a qualcuno | Link condiviso |
| Conservare una copia statica e leggibile | PDF |
| Salvare note modificabili e consultabili | Esportazione TXT locale |
| Fare il backup dei dati dell’account | Esportazione ufficiale dei dati |

[ChatGPT Session Saver](/it/tools/session-saver/) salva una conversazione attiva come note TXT locali organizzate in domande e risposte. È utile se mantenere il collegamento tra ogni domanda e la relativa risposta conta più che creare un archivio dell’intero account.

## Link condiviso o file locale?

Un link condiviso permette di accedere ai contenuti, ma non ti fornisce una copia locale. OpenAI specifica che i link condivisi di un account personale possono essere aperti da chiunque li possieda. Controlla quindi la conversazione prima di condividerla. Se vuoi conservare e riutilizzare una copia personale, è preferibile un file TXT o PDF locale, invece di un URL che altre persone potrebbero aprire o inoltrare. [Leggi le indicazioni di OpenAI sui link condivisi](https://help.openai.com/en/articles/7925741-chatgpt-shared-links-faq).

## Scegliere in base all’obiettivo

* Usa l’**esportazione ufficiale dei dati** per i dati dell’account.
* Scegli un **link condiviso** per mostrare una conversazione a un’altra persona.
* Preferisci il **PDF** se vuoi conservare l’impaginazione visiva.
* Usa l’**esportazione TXT locale** per cercare, modificare e riutilizzare una chat attiva.

## Continua con la guida giusta

* [Esportare una singola conversazione di ChatGPT](/it/notes/export-single-chatgpt-conversation/)
* [Esportare chat lunghe di ChatGPT senza perdere il contesto](/it/notes/export-long-chatgpt-chats/)
* [ChatGPT Session Saver](/it/tools/session-saver/)

## FAQ

### L’esportazione dei dati di ChatGPT equivale a esportare una singola conversazione?

No. L’esportazione dei dati riguarda l’intero account. L’esportazione di una singola chat serve a conservare una conversazione specifica in un formato pratico.

### Un link condiviso di ChatGPT è un’esportazione locale?

No. Un link condiviso è un URL che consente di visualizzare il contenuto condiviso. Non è un file locale riutilizzabile.

