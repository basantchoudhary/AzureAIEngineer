"""Plain-language lessons for Domain 2 (implement generative AI and agentic solutions).
Rules for this file: full sentences, every term defined before use, no analogies, no arrow chains in prose.
Facts come from lessons_d2.py, which was checked against Microsoft Learn."""

L = "https://learn.microsoft.com/en-us/azure/foundry/"


def node(title, body="", cls=""):
    return f'<div class="node {cls}"><b>{title}</b>{body}</div>'


def flow(*parts):
    out = []
    for i, p in enumerate(parts):
        if i:
            out.append('<div class="arr" aria-hidden="true">→</div>')
        out.append(p)
    return '<div class="flow">' + "".join(out) + "</div>"


def html():
    s = """
<section class="plain" id="plain-words-d2">
<div class="eyebrow"><b>Start here</b>Domain 2, in plain words</div>
<h2>Read these lessons first</h2>
<p class="lede">The cards further down are short notes for revision. They assume you already know the terms. These lessons explain the same material step by step, with pictures. <em>Read them in order, then do the practice bank.</em></p>
<div class="frame"><b>How each lesson is built.</b> It starts with the problem the feature solves, defines the words, shows a picture, then lists what the exam asks and the mistakes that cost marks.</div>

<div class="box"><h4>Words used in this domain</h4>
<dl class="gloss">
<dt>Model</dt><dd>The AI program that reads text (or images) and writes an answer.</dd>
<dt>Deployment</dt><dd>A running copy of a model that you create in your Foundry resource and give a name. Your code calls the deployment by that name.</dd>
<dt>Project endpoint</dt><dd>The web address of one Foundry project. Your code connects to it.</dd>
<dt>Entra ID</dt><dd>Microsoft's sign-in system. Code that uses it proves who it is with a temporary token instead of a stored secret key.</dd>
<dt>Responses API</dt><dd>The call your code makes to ask a model or an agent for an answer.</dd>
<dt>Agent</dt><dd>A model that has instructions and tools and can decide which steps to take to finish a job.</dd>
<dt>Tool</dt><dd>An action an agent can use, such as searching documents, running code or calling a web service.</dd>
<dt>Conversation</dt><dd>A stored record of one chat between a user and an agent. Each model answer inside it is called a response.</dd>
<dt>RAG (retrieval-augmented generation)</dt><dd>First fetch the passages that matter from your own content, then ask the model to answer using only those passages.</dd>
<dt>MCP (Model Context Protocol)</dt><dd>A standard way for an agent to connect to a server that offers tools.</dd>
<dt>Guardrail</dt><dd>A rule that checks what goes into or out of the AI while the app is running, and can block it.</dd>
<dt>Evaluator</dt><dd>A test that reads an AI answer and gives it a score or a pass or fail.</dd>
<dt>Trace</dt><dd>A record of every step a run took, saved so you can look at it later.</dd>
<dt>Preview</dt><dd>A feature that is not yet generally available. When an exam question asks for a fully released feature, a preview feature is the wrong answer.</dd>
</dl></div>
</section>

<section class="plain" id="p1">
<div class="eyebrow"><b>Lesson 1</b>Build generative applications</div>
<h2>Connecting your code to Foundry and calling a model</h2>
<p><b>The problem.</b> Your application needs to ask a model a question. To do that, it must find the right Foundry project, prove who it is, and call a model that someone has deployed. Microsoft wants this done without secret keys wherever possible, because a key gives full access to whoever holds it.</p>
""" + flow(
        node("Project endpoint", "The address of your project, in the form <span class='k'>https://&lt;resource&gt;.services.ai.azure.com/api/projects/&lt;project&gt;</span>."),
        node("Credential", "Your Entra ID identity, created with <span class='k'>DefaultAzureCredential()</span>. No key is stored.", "check"),
        node("Project client", "<span class='k'>AIProjectClient(endpoint, credential)</span> from the package <span class='k'>azure-ai-projects</span>."),
        node("OpenAI-compatible client", "Made with <span class='k'>project.get_openai_client()</span>."),
        node("Call", "<span class='k'>client.responses.create(model=..., input=...)</span>"),
    ) + """
<p class="note">The picture shows the five steps in order. The model is named by its deployment name, so a model must be deployed before the last step works.</p>

<h3>Choosing and deploying a model</h3>
<p>The model catalogue holds several kinds of model: small, large, reasoning, multimodal (able to work with more than text) and code. You pick one, then create a deployment of it. Global Standard is a good deployment type to start with. Only the preview instant models skip the deployment step.</p>
<p>Which model you pick depends on the limit in the question: cost, speed, or the kind of input. A bigger model is not the default right answer.</p>
<div class="box"><h4>Reasoning models behave differently</h4>
<div class="tbl"><table><thead><tr><th></th><th>Classic model</th><th>Reasoning model</th></tr></thead><tbody>
<tr><td><b>Settings that work</b></td><td>temperature, top_p, max_tokens</td><td><span class="k">max_output_tokens</span> and <span class="k">reasoning_effort</span></td></tr>
<tr><td><b>Setting that causes an error</b></td><td>None of these</td><td>temperature, top_p and max_tokens are rejected</td></tr>
<tr><td><b>Billing</b></td><td>Output tokens</td><td>Reasoning tokens are billed as output tokens</td></tr>
</tbody></table></div>
<p class="note">A developer message does the same job as a system message. Send one or the other, not both.</p></div>

<div class="box"><h4>What the exam asks</h4><ul>
<li>"Which authentication should the code use to connect to a project?" Entra ID, through DefaultAzureCredential. Agents and evaluations do not work with keys at all.</li>
<li>"A call to a reasoning model fails after you added max_tokens. What is wrong?" Reasoning models reject max_tokens. Use max_output_tokens.</li>
<li>"A team must pick a model for a low-cost, fast task." Match the model to the stated limit, not to size.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>The class <span class="k">AzureOpenAI()</span> with an <span class="k">api-version</span> is the older pattern. The newer pattern uses the project client, or <span class="k">OpenAI(base_url=".../openai/v1/")</span> with an Entra token and no api-version.</li>
<li>Code written for version 1.x of azure-ai-projects does not run on version 2.x.</li>
<li>Choosing the biggest model because it sounds best.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-c1">d2-c1</a> · <a href="practice.html#Q-d2-q18">d2-q18</a> · <a href="practice.html#Q-d2-q12">d2-q12</a> · <a href="{L}quickstarts/get-started-code" target="_blank" rel="noopener">Microsoft Learn: quickstart</a> · <a href="{L}openai/how-to/reasoning" target="_blank" rel="noopener">Microsoft Learn: reasoning models</a></p>
</section>

<section class="plain" id="p2">
<div class="eyebrow"><b>Lesson 2</b>Build generative applications and agents</div>
<h2>Giving the AI your own knowledge: RAG and memory</h2>
<p><b>The problem.</b> A model knows nothing about your company's documents, and nothing about the person it is talking to. If you ask anyway, it may invent an answer. The fix is to find the right information first and hand it to the model. Foundry offers four ways to do that, and each fits a different source of information.</p>
""" + flow(
        node("1. Index", "Put your content into Azure AI Search so it can be searched."),
        node("2. Attach", "Give the agent the Search tool, or a knowledge base."),
        node("3. Retrieve", "The agent fetches the best passages for the question."),
        node("4. Answer", "The agent answers from those passages and cites them."),
    ) + """
<div class="box"><h4>Which source goes with which feature</h4>
<div class="tbl"><table><thead><tr><th>The information is…</th><th>Use</th><th>Status</th></tr></thead><tbody>
<tr><td>Facts the agent learned about one user, kept across chats</td><td>Memory</td><td>Preview</td></tr>
<tr><td>Curated knowledge that belongs to the whole organisation</td><td>Foundry IQ, which connects agents to knowledge bases over MCP</td><td></td></tr>
<tr><td>Files the user brings into this chat</td><td>File search</td><td></td></tr>
<tr><td>Your own indexed content</td><td>The Azure AI Search tool</td><td></td></tr>
</tbody></table></div></div>
<h3>Facts about the Search tool</h3>
<ul>
<li>The setting <span class="k">query_type</span> defaults to <span class="k">vector_semantic_hybrid</span>. Hybrid means it combines meaning-based search with exact keyword matching.</li>
<li>The setting <span class="k">top_k</span>, the number of passages returned, defaults to 5.</li>
<li>The project's managed identity needs the roles Search Index Data Contributor and Search Service Contributor on the search service.</li>
</ul>
<h3>Facts about memory</h3>
<ul>
<li>There are three memory types: user profile, chat summary and procedural.</li>
<li>The limits are 100 scopes per store and 10,000 memories per scope.</li>
<li>Memory does not support virtual networks (VNet).</li>
</ul>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"Employees need answers from shared company policies." Foundry IQ, not file search.</li>
<li>"The agent should remember a user's preferences next week." Memory.</li>
<li>"Users upload a contract and ask about it." File search.</li>
<li>"Searches for product code X-4471 keep missing." Pure vector search misses exact codes. Use hybrid search.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Using pure vector search for exact codes and IDs. Hybrid catches them.</li>
<li>Using file search for shared company knowledge. It is for documents the user uploads.</li>
<li>Choosing memory when the question demands a generally available feature. Memory is preview.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-n1">d2-n1</a> · <a href="practice.html#Q-d2-m2">d2-m2</a> · <a href="{L}agents/how-to/tools/ai-search" target="_blank" rel="noopener">Microsoft Learn: Search tool</a> · <a href="{L}agents/concepts/what-is-memory" target="_blank" rel="noopener">Microsoft Learn: memory</a></p>
</section>

<section class="plain" id="p3">
<div class="eyebrow"><b>Lesson 3</b>Build agents</div>
<h2>Two kinds of agent, and how a conversation is stored</h2>
<p><b>The problem.</b> You must decide who runs the agent's logic. Sometimes a description is enough: which model, which instructions, which tools. Other times you need your own program with its own logic. Foundry supports both. You also need somewhere to keep the chat history between turns.</p>
<div class="tbl"><table><thead><tr><th></th><th>Prompt agent</th><th>Hosted agent</th></tr></thead><tbody>
<tr><td><b>What it is</b></td><td>A declaration of a model, instructions and tools. Foundry runs it.</td><td>Your own code, packaged in a container.</td></tr>
<tr><td><b>Built with</b></td><td><span class="k">project.agents.create_version(agent_name, PromptAgentDefinition(...))</span></td><td>A container using Agent Framework, LangGraph or other frameworks</td></tr>
<tr><td><b>Status</b></td><td>Generally available</td><td></td></tr>
</tbody></table></div>
<p>Every change you make to a prompt agent creates a new <b>agent version</b>. Versions are saved automatically, which helps with release pipelines. A Responses call made without a stored agent is called an ephemeral agent.</p>

<h3>Conversations</h3>
<p>In the current agent system, called agents v2, the chat history is kept in a <b>conversation</b> object. Each model turn inside it is a <b>response</b>.</p>
""" + flow(
        node("Get a client for the agent", "<span class='k'>project.get_openai_client(agent_name=...)</span>"),
        node("Create a conversation", "<span class='k'>conversations.create()</span>"),
        node("Send a turn", "<span class='k'>responses.create(conversation=conv.id, input=...)</span>"),
    ) + """
<div class="box"><h4>Old words and new words</h4>
<div class="tbl"><table><thead><tr><th>Classic API</th><th>Current API (v2)</th></tr></thead><tbody>
<tr><td>Thread</td><td>Conversation</td></tr>
<tr><td>Run</td><td>Response</td></tr>
<tr><td>Assistant</td><td>Agent version</td></tr>
</tbody></table></div></div>
<ul>
<li>Agents in one project share conversation storage. Other projects cannot see it.</li>
<li>The standard setup stores conversations in your own Cosmos DB account.</li>
</ul>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"You need your own orchestration code inside a container." A hosted agent.</li>
<li>"You need to roll back an agent after a bad change." Each change made an agent version, so go back to the earlier one.</li>
<li>"Which object holds the chat history in agents v2?" A conversation.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li><span class="k">create_agent</span> and assistants belong to the classic API. Version 2 uses <span class="k">create_version</span>.</li>
<li>If an answer option talks about threads and runs, it is describing the classic API.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-q9">d2-q9</a> · <a href="practice.html#Q-d2-o1">d2-o1</a> · <a href="{L}agents/overview" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>

<section class="plain" id="p4">
<div class="eyebrow"><b>Lesson 4</b>Build agents</div>
<h2>Tools: how an agent takes action</h2>
<p><b>The problem.</b> A model on its own can only write text. To search, calculate, or change a record, it needs tools. Each tool has a name, a description and a JSON schema, which lists the arguments the tool accepts. The model reads these and decides when to call it.</p>
<h3>Function calling: your code does the work</h3>
""" + flow(
        node("1. You define", "A function name, description and argument schema."),
        node("2. Model asks", "It returns a function-call item with the arguments."),
        node("3. Your app runs it", "The function runs in your code, not in Foundry.", "check"),
        node("4. You reply", "Send the output back so the model can finish."),
    ) + """
<ul>
<li>Built-in tools: code interpreter, file search, Azure AI Search, OpenAPI, MCP, Azure Functions, Bing grounding, web search and A2A.</li>
<li>Computer use and memory are preview.</li>
<li>The setting <span class="k">tool_choice</span> takes one of three values: <span class="k">auto</span> (the model decides), <span class="k">required</span> (it must call a tool) or <span class="k">none</span> (it may not).</li>
</ul>

<h3>MCP tools and the toolbox</h3>
<p>MCP is a standard way to connect an agent to a server that offers tools. You add one with <span class="k">MCPTool(server_label, server_url, require_approval=...)</span>. A <b>toolbox</b> lets you share a curated set of tools with many agents through one MCP endpoint.</p>
""" + flow(
        node("Model wants a tool", "It sends an approval request first."),
        node("A person decides", "You approve or reject.", "check"),
        node("Call runs", "Only after approval."),
    ) + """
<ul>
<li><span class="k">require_approval</span> defaults to <span class="k">always</span>.</li>
<li>A non-streaming MCP call times out after 100 seconds. Use background mode for longer work.</li>
<li>A private MCP server needs the Standard setup with your own virtual network.</li>
</ul>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"Who executes a function-calling tool?" Your application, not Foundry.</li>
<li>"An MCP tool can change customer records, and a person must confirm each change." Keep <span class="k">require_approval</span> on its default of always.</li>
<li>"An MCP call to a slow server fails at about 100 seconds." Use background mode.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Setting <span class="k">require_approval="never"</span> on a tool that writes data. That removes the human check.</li>
<li>Bing grounding and web search send queries outside the Azure compliance boundary.</li>
<li>The Azure Functions tool needs the Standard agent setup.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-q14">d2-q14</a> · <a href="practice.html#Q-d2-m1">d2-m1</a> · <a href="practice.html#Q-d2-q11">d2-q11</a> · <a href="practice.html#Q-d2-q16">d2-q16</a> · <a href="practice.html#Q-d2-y2">d2-y2</a> · <a href="{L}agents/overview" target="_blank" rel="noopener">Microsoft Learn: agents</a> · <a href="{L}agents/how-to/tools/model-context-protocol" target="_blank" rel="noopener">Microsoft Learn: MCP</a></p>
</section>

<section class="plain" id="p5">
<div class="eyebrow"><b>Lesson 5</b>Workflows and multi-agent solutions</div>
<h2>Fixed pipelines, and agents that hand work to each other</h2>
<p><b>The problem.</b> Some jobs have the same steps every time. Others need the model to choose the steps. Some need several agents with different skills. Choosing the wrong structure makes the system either rigid or unpredictable.</p>
""" + flow(
        node("Are the steps always the same?", "", "check"),
        node("Yes: workflow", "A fixed graph of model calls, tools and rules."),
        node("No: agent", "The model chooses the steps."),
        node("Work must pass between agents", "Use the A2A tool.", "n5"),
    ) + """
<ul>
<li>For new code, use Microsoft Agent Framework for both workflows and agents. Version 1.0 exists for Python and .NET and succeeds Semantic Kernel and AutoGen.</li>
<li>The A2A (agent-to-agent) tool lets one agent delegate work to another. Agent A gets an <span class="k">a2a</span> tool that points to agent B. A hands over the task, B answers, and both traces join in Application Insights. The A2A tool follows protocol version 1.0 and is generally available.</li>
</ul>
<div class="box"><h4>Retirement dates to remember</h4>
<div class="tbl"><table><thead><tr><th>Feature</th><th>What happens</th></tr></thead><tbody>
<tr><td>Foundry Workflows (preview)</td><td>Retires on 1 December 2026</td></tr>
<tr><td>Prompt flow</td><td>Retires on 20 April 2027</td></tr>
<tr><td>Connected Agents</td><td>Not available in the new Agent Service</td></tr>
</tbody></table></div></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"A new long-lived build needs a multi-step pipeline." Agent Framework workflows.</li>
<li>"One agent must pass a task to a specialist agent." The A2A tool.</li>
<li>"The steps are the same every time." A workflow, not an agent.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Choosing Prompt flow or Foundry Workflows for a new long-lived build. Those are the retiring answers.</li>
<li>Choosing Connected Agents. That is the classic answer.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-q13">d2-q13</a> · <a href="practice.html#Q-d2-q10">d2-q10</a> · <a href="https://learn.microsoft.com/en-us/agent-framework/overview/" target="_blank" rel="noopener">Microsoft Learn: Agent Framework</a> · <a href="{L}agents/how-to/tools/agent-to-agent" target="_blank" rel="noopener">Microsoft Learn: A2A</a></p>
</section>

<section class="plain" id="p6">
<div class="eyebrow"><b>Lesson 6</b>Build agents</div>
<h2>Safeguards: keeping a person in charge of risky actions</h2>
<p><b>The problem.</b> An agent that can act can also act wrongly. Reading a record is low risk. Changing a record or sending money cannot easily be undone. You need a plan for which actions need a person to approve them.</p>
""" + flow(
        node("1. Sort actions", "Read, write, or cannot be undone."),
        node("2. Require approval on writes", "Keep MCP approval on, or add a gate around function calls.", "check"),
        node("3. Add guardrails", "Check at the tool call and at the tool response."),
    ) + """
<div class="box"><h4>The four places a guardrail can check an agent</h4>
<div class="tbl"><table><thead><tr><th>Place</th><th>What is checked</th><th>Status</th></tr></thead><tbody>
<tr><td>User input</td><td>What the user sent</td><td></td></tr>
<tr><td>Output</td><td>What the agent answers</td><td></td></tr>
<tr><td>Tool call</td><td>What the agent is about to ask a tool to do</td><td>Preview</td></tr>
<tr><td>Tool response</td><td>What the tool sent back</td><td>Preview</td></tr>
</tbody></table></div></div>
<ul>
<li>Guardrails for agents are preview.</li>
<li>The annotate-only option, which records a finding without blocking, is not available for agents.</li>
<li>An agent's own guardrail fully replaces the guardrail of its model. It does not add to it.</li>
</ul>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"Every claim update must be confirmed by a handler." Keep MCP approval on for the writing tool.</li>
<li>"A guardrail is set on both the model and the agent. Which applies to the agent?" The agent's own, fully.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Treating a guardrail as a replacement for human approval. A guardrail detects risk. It does not replace a person.</li>
<li>Expecting annotate-only on agents.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-q11">d2-q11</a> · <a href="practice.html#Q-d2-s1">d2-s1</a> · <a href="practice.html#Q-d2-s2">d2-s2</a> · <a href="practice.html#Q-d2-s3">d2-s3</a> · <a href="{L}guardrails/guardrails-overview" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>

<section class="plain" id="p7">
<div class="eyebrow"><b>Lesson 7</b>Evaluate and improve</div>
<h2>Evaluating models, agents and answers</h2>
<p><b>The problem.</b> You cannot tell by reading a few answers whether an AI app is good. Foundry ships built-in evaluators that score answers. You run them on a dataset before release, and on a sample of live traffic afterwards.</p>
""" + flow(
        node("1. Upload", "A JSONL dataset."),
        node("2. Pick evaluators", "Named <span class='k'>builtin.&lt;name&gt;</span>."),
        node("3. Create the evaluation", "<span class='k'>evals.create</span>"),
        node("4. Run it", "<span class='k'>evals.runs.create</span>"),
    ) + """
<h3>Evaluators for a RAG answer</h3>
<ul>
<li>Retrieval, groundedness and relevance. Groundedness asks whether every claim is supported by the retrieved passages and scores from 1 to 5.</li>
<li>Groundedness Pro gives pass or fail and needs no judge model deployment.</li>
<li>Safety evaluators, such as violence, protected material and indirect attack, need no model parameter.</li>
<li>The default pass threshold is 3 on the 1 to 5 scale.</li>
</ul>
<h3>Evaluators for an agent</h3>
<div class="tbl"><table><thead><tr><th>Evaluator</th><th>The question it answers</th></tr></thead><tbody>
<tr><td>Intent resolution</td><td>Did the agent understand what the user wanted?</td></tr>
<tr><td>Task adherence</td><td>Did it follow its instructions?</td></tr>
<tr><td>Task completion</td><td>Did it finish the job?</td></tr>
<tr><td>Tool selection</td><td>Did it choose the right tool?</td></tr>
<tr><td>Tool input accuracy</td><td>Did it give the tool the right arguments?</td></tr>
<tr><td>Tool call accuracy</td><td>Overall, were the calls right?</td></tr>
</tbody></table></div>
<ul>
<li>The setting for evaluation level is <span class="k">turn</span> (the default) or <span class="k">conversation</span>.</li>
<li>Continuous evaluation scores a sample of live traffic. Alerts go through Azure Monitor.</li>
</ul>
<h3>Adding a critic step</h3>
<p>A critic step means checking an answer before it is used. The agent generates an answer, an evaluator such as groundedness or task adherence checks it, and if it fails the answer is revised or handed to a person. A judge evaluator needs its own model deployment, except Groundedness Pro and the safety evaluators. The documentation favours evaluating before raising reasoning effort.</p>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"The model invents facts that are not in the retrieved passages." Groundedness, not relevance or coherence.</li>
<li>"You cannot deploy a judge model." Groundedness Pro or a safety evaluator.</li>
<li>"Did the agent call the right tool with the right arguments?" Tool call accuracy, tool selection and tool input accuracy.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Naming relevance or coherence for made-up content. Fabrication is a groundedness problem.</li>
<li>Using coherence and fluency to judge tool use. They do not say whether tools were used correctly.</li>
<li>Calling the model twice on every request. That doubles cost before you know what is wrong.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-n2">d2-n2</a> · <a href="practice.html#Q-d2-y1">d2-y1</a> · <a href="practice.html#Q-d2-q17">d2-q17</a> · <a href="{L}concepts/built-in-evaluators" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>

<section class="plain" id="p8">
<div class="eyebrow"><b>Lesson 8</b>Optimise and operationalise</div>
<h2>Tuning answers, tracing runs and routing between models</h2>
<p><b>The problem.</b> Once an app works, you need to improve answers without spending too much, and you need to see what happened when something goes wrong.</p>
<h3>Tuning, in order</h3>
""" + flow(
        node("1. Prompt", "Clear instructions and examples."),
        node("2. Parameters", "Classic models: temperature and top_p. Reasoning models: <span class='k'>reasoning_effort</span> and <span class='k'>max_output_tokens</span>."),
        node("3. Measure first", "Raise effort only after evaluation shows a need.", "check"),
    ) + """
<ul>
<li><span class="k">reasoning_effort</span> ranges from <span class="k">none</span> to <span class="k">max</span>, depending on the model.</li>
<li><span class="k">max_output_tokens</span> includes reasoning tokens.</li>
<li>Parallel tool calls are not supported at <span class="k">minimal</span> effort.</li>
</ul>
<h3>Tracing with Application Insights</h3>
<p>Application Insights is Azure's monitoring service. Connect it to the project, and traces appear with no code change.</p>
""" + flow(
        node("Connect", "Link Application Insights to the project."),
        node("Server-side traces", "They appear on their own and show in the portal for 90 days."),
        node("Optional", "Add client-side spans in code for more detail."),
    ) + """
<ul>
<li>Tracing is generally available for prompt and hosted agents. It is preview for workflow and external agents.</li>
<li>Querying traces needs the Log Analytics Reader role.</li>
</ul>
<h3>Model router</h3>
<p>A model router picks among several models for you. It has Balanced, Quality and Cost modes, and it uses the context window of the smallest model in the group. Rules-first logic means you write fixed rules for the clear cases and use a model only where rules cannot decide.</p>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"Answers are weak. What first?" Improve the prompt and measure, before raising reasoning effort.</li>
<li>"You need traces and the question says no code changes." Connect Application Insights.</li>
<li>"Who can query traces?" A person with Log Analytics Reader.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Raising effort before measuring. It is the costly answer.</li>
<li>Choosing "add OpenTelemetry spans in code" when the question says no code changes.</li>
<li>Assuming tracing is generally available for every agent type. Workflow and external agents are preview.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-q12">d2-q12</a> · <a href="practice.html#Q-d2-q17">d2-q17</a> · <a href="practice.html#Q-d2-q15">d2-q15</a> · <a href="{L}openai/how-to/reasoning" target="_blank" rel="noopener">Microsoft Learn: reasoning</a> · <a href="{L}observability/how-to/trace-agent-setup" target="_blank" rel="noopener">Microsoft Learn: tracing</a></p>
</section>
""".replace("{L}", L)
    return s
