"""Plain-language lesson for Domain 1: monitoring search ingestion, index health, relevance, and a Foundry app.
Rules for this file: full sentences, every term defined before use, no analogies, no arrow chains in prose.
Facts were checked against Microsoft Learn (links in the closing note)."""
from d1_plain import node, flow, L

SR = "https://learn.microsoft.com/en-us/azure/search/"
OB = "https://learn.microsoft.com/en-us/azure/foundry/observability/"


def html():
    return """
<section class="plain" id="ops5">
<div class="eyebrow"><b>Extra lesson E · Monitoring</b>Plan and manage</div>
<h2>What to watch after release: search ingestion, index health, relevance, and the Foundry app</h2>
<p><b>The problem.</b> An AI app that answers from your documents can go wrong at four different places. The indexer may stop loading new files. The index may be missing documents or running out of space. The search may return the wrong passages or may be slow. The model may then write an answer that is not supported by those passages. Each place has its own signals, so the exam asks you to match a symptom to the right tool.</p>

<div class="box"><h4>Words used in this lesson</h4>
<dl class="gloss">
<dt>Azure Monitor</dt><dd>The Azure service that collects numbers (metrics) and event records (logs) from Azure resources and lets you chart them and set alerts.</dd>
<dt>Metric</dt><dd>A number measured over time, such as the average search latency in each minute. Azure collects platform metrics automatically.</dd>
<dt>Resource log</dt><dd>A record of individual operations on a resource, such as one search query. Resource logs are not kept until you route them somewhere.</dd>
<dt>Diagnostic setting</dt><dd>The setting that chooses which resource logs to collect and where to send them, for example to a Log Analytics workspace.</dd>
<dt>Log Analytics</dt><dd>The tool in the Azure portal where you query stored logs with the Kusto query language.</dd>
<dt>Application Insights</dt><dd>An Azure Monitor feature that stores telemetry from an application, such as traces, custom events and evaluation results.</dd>
<dt>Execution history</dt><dd>The list of recent runs of one indexer, with start time, end time, counts, errors and warnings.</dd>
<dt>Throttling</dt><dd>The search service dropping requests because more work arrived than it has capacity for.</dd>
<dt>Groundedness</dt><dd>How well an answer stays within the retrieved passages instead of adding content that the passages do not support.</dd>
<dt>Drift</dt><dd>Quality getting worse over time even though you did not change the app.</dd>
<dt>Continuous evaluation</dt><dd>A Foundry rule that scores agent responses as they finish, so you see quality and safety scores for real traffic.</dd>
</dl></div>

<h3>The four places to watch</h3>
""" + flow(
        node("Data source and indexer", "Watch: indexer status, execution history, errors and warnings, documents processed.", "n1"),
        node("Index", "Watch: document count, storage size, vector index size.", "n2"),
        node("Queries", "Watch: search latency, queries per second, throttled queries, query logs, clicks and zero-result queries.", "n3"),
        node("Answer", "Watch: groundedness and relevance scores, safety scores, run success rate, latency, tokens.", "n5"),
    ) + """
<p class="note">The picture follows one question from the loading of files to the answer the user reads. A fault in an earlier box shows up as a weak answer in the last box, so look for the cause at the earliest box that shows a symptom.</p>

<h3>Part 1. Watching the indexer</h3>
<p>An indexer is the part of Azure AI Search that loads content from a data source into an index. You can see its state in the Azure portal, in the Get Indexer Status REST call, or with a client library. The portal list refreshes every few minutes, so select Refresh to see a new run at once.</p>
<div class="tbl"><table><thead><tr><th>Status in the portal</th><th>What it means</th></tr></thead><tbody>
<tr><td>In Progress</td><td>A run is active. Large indexers can run for a long time, so the status can stay In Progress.</td></tr>
<tr><td>Success</td><td>The run finished. It can still contain failed documents, as long as the number of errors stayed below the indexer's Max failed items setting.</td></tr>
<tr><td>Failed</td><td>The number of errors went above Max failed items, so indexing stopped.</td></tr>
<tr><td>Reset</td><td>The indexer's change tracking was reset, so the next run reads all documents again, not only the changed ones.</td></tr>
</tbody></table></div>
<ul>
<li>The execution details list shows up to the 50 most recent runs. Each run shows its start and end time and any errors and warnings. You can download the details of a run as a CSV file.</li>
<li>Errors are tied to a document, so a document that failed appears with its key. Warnings do not stop indexing. For example, a file with no text to read can raise a warning and that is not always a problem.</li>
<li>The REST status has two different status values. The top-level status describes the indexer itself, and running there means the indexer is set up and available, not that a run is active. Each entry in the execution history has its own status for that one run.</li>
</ul>

<h3>Part 2. Watching the index</h3>
<p>The Get Index Statistics call, and the index page in the portal, report three numbers: the document count, the storage size in bytes, and the size of the vector fields. These figures are collected every few minutes, not in real time, so they can lag behind recent indexing. A document count lower than you expect means that documents were skipped or failed in the indexer. If the index is chunked, each chunk counts as one document. Get Service Statistics gives the totals for the whole service.</p>

<h3>Part 3. Azure Monitor for the search service</h3>
<div class="tbl"><table><thead><tr><th>Signal</th><th>What it shows</th><th>Do you set it up?</th></tr></thead><tbody>
<tr><td>Platform metrics</td><td>Search latency, search queries per second, throttled search queries percentage, storage usage by index, documents processed count (with a Failed dimension), skill execution count.</td><td>No. Azure Monitor collects them automatically.</td></tr>
<tr><td>Resource logs</td><td>One record for each operation, with its name, duration and result. Query operations are named such as Query.Search. They are stored in the AzureDiagnostics table.</td><td>Yes. Nothing is kept until you create a diagnostic setting.</td></tr>
<tr><td>Activity log</td><td>Control-plane events, such as creating the service or using an admin key. It does not show the request itself.</td><td>No. It is collected automatically.</td></tr>
<tr><td>Alerts</td><td>Metric alerts on search latency, throttled queries percentage and storage usage are the common ones.</td><td>Yes. You create the alert rule.</td></tr>
</tbody></table></div>
<p>Throttled queries come back as a 503 error or a message that too many requests were sent. Indexing and queries share the same resources, so heavy indexing can raise throttling.</p>

<h3>Part 4. Search traffic analytics and relevance</h3>
<p>The service logs tell you how fast the search ran. They do not tell you whether users found the result useful. Search traffic analytics is a pattern that fills this gap. Your application sends two kinds of custom event to Application Insights: a search event and a click event. A correlation ID, which can be sent in the x-ms-client-request-id header, ties each click to the search that produced it. You can then report the click-through rate and the queries that returned no results. Log only searches that a user started, so that background calls do not skew the numbers. This pattern needs code in your client and needs the Basic tier or above.</p>
<p>Azure AI Search ranks results with scores, such as the BM25 score and the semantic reranker score. A score shows how strongly a result matched the query. It does not prove that the result met the user's need. To measure that, use Foundry evaluators on test queries. The Document Retrieval evaluator compares the retrieved documents with ground-truth relevance labels and reports metrics such as NDCG. The Retrieval evaluator uses a judge model, so it needs no labels.</p>

<h3>Part 5. Watching the Foundry model and agent</h3>
<div class="tbl"><table><thead><tr><th>What you want to know</th><th>Where to look</th><th>Notes</th></tr></thead><tbody>
<tr><td>Is the agent healthy right now?</td><td>The Monitor tab of the agent in Foundry: token usage, latency, run success rate, evaluation scores, red teaming results.</td><td>It reads from the Application Insights resource that is connected to the project. You need access to that resource, and to the Log Analytics workspace for log-based views.</td></tr>
<tr><td>Is the model deployment busy or slow?</td><td>Azure Monitor metrics on the resource, such as Azure OpenAI Requests, Processed Inference Tokens, Time to Response and Time to Last Byte.</td><td>For latency, use these metrics and not the older Latency metric, which Learn says gives misleading results for Azure OpenAI.</td></tr>
<tr><td>Are answers still good on real traffic?</td><td>Continuous evaluation, which scores responses as they complete.</td><td>The default limit is 100 runs per hour. The project's managed identity needs the Foundry User role. It does not apply to agents that run outside Foundry.</td></tr>
<tr><td>Has quality drifted?</td><td>Scheduled evaluation, which runs on a timer over recent traces or over a fixed set of test queries.</td><td>Learn lists scheduled evaluation as the way to detect drift. Scheduled red teaming and evaluation alerts are in preview.</td></tr>
<tr><td>Are there safety events?</td><td>Content safety metrics in Azure Monitor: Blocked Volume, Harmful Volume Detected, Potential Abusive User Count, Safety System Event, Total Volume Sent for Safety Check. Also the safety evaluators in a continuous evaluation.</td><td>Guardrails block at run time. The metrics and evaluators report what happened.</td></tr>
<tr><td>Are answers grounded?</td><td>The Groundedness evaluator, scored from 1 to 5 with a default pass threshold of 3. It needs a judge model deployment.</td><td>Groundedness Pro (preview) gives pass or fail through Azure AI Content Safety and needs no model deployment.</td></tr>
</tbody></table></div>
<p class="note">Groundedness detection in the guardrails of Azure OpenAI is a preview feature that Learn says retires on 30 April 2027. Use the Groundedness evaluator to measure groundedness.</p>

<div class="box"><h4>Who provides what, and what you set</h4>
<div class="tbl"><table><thead><tr><th>Azure provides</th><th>You set or build</th></tr></thead><tbody>
<tr><td>Indexer status, execution history and the portal views</td><td>Max failed items, the schedule, and a person or alert that checks failed runs.</td></tr>
<tr><td>Platform metrics for search and for model deployments, with no setup</td><td>Metric alerts, and a diagnostic setting to keep resource logs.</td></tr>
<tr><td>The Monitor tab, built-in evaluators and the evaluation rules</td><td>The Application Insights connection, the evaluation rule, the judge model deployment, the sampling limit and the Foundry User role for the project identity.</td></tr>
<tr><td>The search traffic analytics pattern and sample code</td><td>The instrumentation in your client, the correlation ID, and the reports.</td></tr>
</tbody></table></div></div>

<div class="box"><h4>What the exam asks</h4><ul>
<li>"An indexer shows Success but the index holds fewer documents than the source. Where do you look?" Open the run in the execution history and read the errors and warnings. A run can succeed while some documents fail, if the failures stay below Max failed items.</li>
<li>"Queries sometimes return 503 during a large indexing job. Which metric confirms the cause?" The Throttled search queries percentage metric. Indexing and queries use the same resources.</li>
<li>"You must see the exact queries users ran and how long each took. What must you configure?" A diagnostic setting that sends the resource logs to a Log Analytics workspace. Metrics alone do not hold the query text.</li>
<li>"You want to be warned when answers from live agent traffic become less grounded. What do you set up?" A continuous evaluation rule with the Groundedness evaluator. Connect Application Insights first, and give the project identity the Foundry User role.</li>
</ul></div>

<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Reading a top-level indexer status of running as proof that a run is in progress. It only says the indexer is set up and available.</li>
<li>Expecting resource logs to exist without a diagnostic setting. Platform metrics are automatic. Resource logs are not.</li>
<li>Treating a search score as a measure of user satisfaction. Use click data and evaluators for that.</li>
<li>Treating index statistics as real time. They are collected every few minutes.</li>
<li>Choosing the older Latency metric to diagnose model latency. Use the Azure OpenAI latency metrics.</li>
<li>Expecting continuous evaluation to work for an agent that runs outside Foundry. It does not.</li>
</ul></div>

<p class="note">Learn pages used:
<a href="{SR}search-monitor-indexers" target="_blank" rel="noopener">monitor indexers</a> ·
<a href="{SR}monitor-azure-cognitive-search" target="_blank" rel="noopener">monitor the search service</a> ·
<a href="{SR}monitor-azure-cognitive-search-data-reference" target="_blank" rel="noopener">monitoring data reference</a> ·
<a href="{SR}search-traffic-analytics" target="_blank" rel="noopener">search traffic analytics</a> ·
<a href="{SR}search-relevance-overview" target="_blank" rel="noopener">relevance</a> ·
<a href="{OB}how-to/how-to-monitor-agents-dashboard" target="_blank" rel="noopener">agent monitoring dashboard</a> ·
<a href="{OB}how-to/continuous-scheduled-evaluation" target="_blank" rel="noopener">continuous and scheduled evaluation</a> ·
<a href="{L}concepts/observability" target="_blank" rel="noopener">observability</a> ·
<a href="{L}concepts/evaluation-evaluators/rag-evaluators" target="_blank" rel="noopener">RAG evaluators</a> ·
<a href="{L}openai/monitor-openai-reference" target="_blank" rel="noopener">Azure OpenAI monitoring reference</a></p>
</section>
""".replace("{SR}", SR).replace("{OB}", OB).replace("{L}", L)
