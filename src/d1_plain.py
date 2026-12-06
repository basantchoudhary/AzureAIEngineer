"""Plain-language lessons for Domain 1 (identity and access, evaluators and safety tools).
Rules for this file: full sentences, every term defined before use, no analogies, no arrow chains in prose.
Facts come from lessons_d1.py, which was checked against Microsoft Learn."""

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
    glossary = """
<section class="plain" id="plain-words">
<div class="eyebrow"><b>Start here</b>Domain 1, in plain words</div>
<h2>Read these lessons first</h2>
<p class="lede">The cards further down are short notes for revision. They assume you already know the terms. These lessons explain the same material step by step, with pictures. <em>Read them in order, then do the practice bank.</em></p>
<div class="frame"><b>Why the old cards were hard to read.</b> They were written as compressed notes: arrows instead of sentences, terms used before they were explained, and comparisons to other products you may not remember. These lessons fix that. Each one starts with the problem, defines the words, shows a picture, then lists what the exam asks.</div>

<div class="box"><h4>Words used on this page</h4>
<dl class="gloss">
<dt>Foundry</dt><dd>Microsoft's platform for building AI apps and agents on Azure.</dd>
<dt>Foundry resource</dt><dd>The main thing you create in Azure for Foundry. It holds your model deployments and your projects.</dd>
<dt>Project</dt><dd>A separate workspace inside the resource, usually one per app or team. Agents and files live in a project.</dd>
<dt>Role</dt><dd>A named bundle of permissions, for example "Foundry User". You give a role to a person or an app.</dd>
<dt>Scope</dt><dd>How much a role covers. A role can be given for a whole subscription, a resource group, one resource, one project, or one agent. A smaller scope is safer.</dd>
<dt>Managed identity</dt><dd>An identity that Azure creates for a project or app. It lets the project sign in to other Azure services, such as Search or Storage, without anyone storing a password.</dd>
<dt>API key</dt><dd>A secret text string. Anyone who has it can use the service. Azure does not check roles for it.</dd>
<dt>Token</dt><dd>Temporary proof of who you are, issued by Microsoft Entra ID after you sign in. Azure checks your roles when you use one.</dd>
<dt>403 error</dt><dd>The service's way of saying "you are signed in, but you are not allowed to do this".</dd>
<dt>Evaluator</dt><dd>A test that reads an AI answer and gives it a score or a pass or fail.</dd>
<dt>Judge model</dt><dd>An AI model, deployed by you, that some evaluators use to read an answer and decide the score. You pay for its tokens.</dd>
<dt>Guardrail</dt><dd>A rule that checks what goes into or out of the AI while the app is running, and can block it.</dd>
</dl></div>
</section>

<section class="plain" id="p1">
<div class="eyebrow"><b>Lesson 1</b>Identity and access</div>
<h2>Who is allowed to do what in Foundry?</h2>
<p><b>The problem.</b> Different people and apps need different things from Foundry. An app only needs to call an agent. A developer needs to build and test. A manager needs to publish agents. An administrator needs to create resources but may not need to build anything. If everyone gets the strongest role, a mistake or a stolen sign-in does far more damage. So Foundry has five roles, from the smallest to the largest.</p>
""" + flow(
        node("Agent Consumer", "Can only call agents. Can be given for just one agent.", "n1"),
        node("Foundry User", "Can build, test and evaluate inside a project. This is the right role for developers.", "n2"),
        node("Project Manager", "Can do what a User does, manage projects, and publish agents. It is the smallest role that can publish.", "n3"),
        node("Account Owner", "Can create resources and projects and manage models. Cannot build agents.", "n4"),
        node("Foundry Owner", "Can do everything, including building.", "n5"),
    ) + """
<p class="note">The picture shows the five roles. Choose the first one that does the job you need.</p>
<div class="box"><h4>How to choose</h4><ol>
<li>Write down what the person or app must do: call an agent, build, publish, or set up resources.</li>
<li>Choose the smallest role that allows it, using the picture above.</li>
<li>Choose the smallest scope: one agent, one project, or the whole resource.</li>
</ol></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"Which role gives a developer the least access that still lets them build?" The answer is Foundry User.</li>
<li>"Which role is the minimum to publish an agent?" The answer is Foundry Project Manager.</li>
<li>"A person is an Owner of the subscription but cannot create an agent. Why?" The Azure roles Owner and Contributor manage Azure resources, but they do not allow using Foundry's data, which includes building agents. Add Foundry User as well.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Do not use the role Azure AI Developer for Foundry projects. It belongs to older hub-based projects and Azure Machine Learning.</li>
<li>Do not use the roles named "Cognitive Services …" for a Foundry project. The one exception is Cognitive Services Usages Reader, which you need to see quota.</li>
<li>A role renamed by Microsoft keeps its role ID, so scripts should use the ID, not the name.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d1-r1">d1-r1</a> · <a href="practice.html#Q-d1-r2">d1-r2</a> · <a href="practice.html#Q-d1-r3">d1-r3</a> · <a href="{L}concepts/rbac-foundry" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>

<section class="plain" id="p2">
<div class="eyebrow"><b>Lesson 2</b>Identity and access</div>
<h2>Every request is checked twice</h2>
<p><b>The problem.</b> When an agent searches your documents, two different identities are involved. First, a person or app calls Foundry. Second, the project itself calls Azure AI Search or Storage to fetch the data. Each call is checked on its own, so a missing role at either step gives a 403 error.</p>
""" + flow(
        node("Person or app", "Signs in with their own identity."),
        node("Check 1", "Does this person or app have a Foundry role at the right scope?", "check"),
        node("Foundry project", "Runs the agent."),
        node("Check 2", "Does the project's managed identity have a data role on the service it calls?", "check"),
        node("Search or Storage", "Holds your documents."),
    ) + """
<div class="box"><h4>Where each role goes</h4>
<div class="tbl"><table><thead><tr><th>Check</th><th>Who needs the role</th><th>Examples of roles</th></tr></thead><tbody>
<tr><td>Check 1</td><td>The person or app that calls Foundry</td><td>Foundry User, Agent Consumer</td></tr>
<tr><td>Check 2</td><td>The project's managed identity</td><td>Storage Blob Data Reader on a storage account. Search Index Data Contributor and Search Service Contributor on Azure AI Search, for the Search tool.</td></tr>
</tbody></table></div></div>
<div class="box"><h4>Scope, from largest to smallest</h4>
""" + flow(node("Subscription"), node("Resource group"), node("Foundry resource"), node("Project"), node("Agent")) + """
<p class="note">A role given at a larger scope also applies to everything below it. A role given at agent scope only applies when someone calls that one agent.</p></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"An agent's Search tool returns a 403 even though the developer has a Search role. Why?" The project's managed identity makes that call, so the project identity needs the role.</li>
<li>"Who needs access to view quota and check what can be deployed?" Cognitive Services Usages Reader, given at <b>subscription</b> scope. Giving it at resource or project scope does not work.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>An Agent Consumer role given at project scope lets the holder call <b>every</b> agent in the project, not one.</li>
<li>The Azure portal can give Agent Consumer only at account scope. To give it at project or agent scope, use the Azure CLI.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d1-r4">d1-r4</a> · <a href="practice.html#Q-d1-r5">d1-r5</a> · <a href="practice.html#Q-d1-r6">d1-r6</a></p>
</section>

<section class="plain" id="p3">
<div class="eyebrow"><b>Lesson 3</b>Identity and access</div>
<h2>Keys or tokens: which should you use?</h2>
<p><b>The problem.</b> There are two ways to prove who you are to Foundry. A key is simple but gives full access. A token respects roles. The exam wants you to prefer tokens.</p>
<div class="tbl"><table><thead><tr><th></th><th>API key</th><th>Token from Entra ID</th></tr></thead><tbody>
<tr><td><b>What it is</b></td><td>A secret string you copy into your code</td><td>Temporary proof issued after you sign in</td></tr>
<tr><td><b>Are roles checked?</b></td><td>No. The holder gets full access.</td><td>Yes. Only what your roles allow.</td></tr>
<tr><td><b>Works for agents and evaluations?</b></td><td>No. Those need Entra ID.</td><td>Yes.</td></tr>
<tr><td><b>Advice</b></td><td>Turn keys off where you can.</td><td>Use this. The token audience for the v1 API and projects is <span class="k">https://ai.azure.com/.default</span>.</td></tr>
</tbody></table></div>
<div class="box"><h4>Which roles go with which kind of resource</h4>
<div class="tbl"><table><thead><tr><th>You are using</th><th>Use roles named</th><th>Example</th></tr></thead><tbody>
<tr><td>A Foundry resource and its projects</td><td>Foundry roles</td><td>Foundry User</td></tr>
<tr><td>A standalone Azure OpenAI or Azure AI services resource</td><td>Cognitive Services roles</td><td>Cognitive Services OpenAI User</td></tr>
<tr><td>An older hub-based project</td><td>Azure AI Developer and Azure Machine Learning roles</td><td>Azure AI Developer</td></tr>
</tbody></table></div></div>
<div class="box"><h4>Facts the exam likes</h4><ul>
<li>Creating a resource or project <b>in the portal</b> automatically gives Foundry User to you and to the project identity, if you are allowed to assign roles. Creating it with the SDK or CLI does not.</li>
<li>Fine-tuning a model needs permission on both sides: Foundry Owner, or Foundry User together with Foundry Account Owner.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Thinking that roles can limit someone who holds a key. They cannot.</li>
<li>Using Cognitive Services OpenAI User on a Foundry project. Use Foundry User.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d1-r7">d1-r7</a> · <a href="{L}concepts/authentication-authorization-foundry" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>

<section class="plain" id="p4">
<div class="eyebrow"><b>Lesson 4</b>Measuring and protecting AI</div>
<h2>Four tools that check an AI app, and when each one runs</h2>
<p><b>The problem.</b> You want to know three things: is the AI good enough, can it be attacked, and can you stop a bad answer before a user sees it? Foundry has a different tool for each. The exam often asks you to tell them apart, because their names sound alike.</p>
<div class="box"><h4>Before release</h4>
""" + flow(
        node("Evaluator", "Runs your test questions through the AI and scores the answers."),
        node("AI Red Teaming Agent", "Attacks your AI on purpose and reports how many attacks worked."),
    ) + """</div>
<div class="box"><h4>After release, while real users are using it</h4>
""" + flow(
        node("Guardrail", "Checks every input, output and tool call, and can <b>block</b>.", "n5"),
        node("Continuous evaluation", "Scores a sample of live answers. It cannot block."),
        node("Tracing", "Records every step of every run so you can look back."),
    ) + """</div>
<div class="tbl"><table><thead><tr><th>Tool</th><th>When it runs</th><th>Can it block?</th><th>In plain words</th></tr></thead><tbody>
<tr><td><b>Evaluator</b></td><td>On a test dataset, before release</td><td>No</td><td>Scores answers so you can see how good the AI is.</td></tr>
<tr><td><b>Continuous evaluation</b></td><td>On a sample of live answers</td><td>No</td><td>Scores answers users have already seen.</td></tr>
<tr><td><b>Guardrail</b></td><td>On every live request</td><td><b>Yes</b></td><td>Stops a bad input or output from getting through.</td></tr>
<tr><td><b>AI Red Teaming Agent</b></td><td>Before release</td><td>No</td><td>Creates attacks and reports an attack success rate.</td></tr>
<tr><td><b>Tracing</b></td><td>On every run</td><td>No</td><td>Records what happened, step by step, for debugging and audit.</td></tr>
</tbody></table></div>
<div class="box"><h4>Who provides these? Do you build them?</h4>
<p><b>Evaluators: Azure provides them. You do not build the built-in ones.</b> Microsoft Foundry includes a catalog of built-in evaluators that need no custom code and no hosting. You do three things: pick the evaluators, give them data (a test dataset, an agent, or recorded traces) with each field mapped, and, for the AI-assisted ones, point them at a judge model that you have deployed. The safety evaluators run on Microsoft's side, so they need no judge model.</p>
<p><b>Custom evaluators are optional.</b> Build one only when no built-in evaluator measures what your business needs. You can mix built-in and custom evaluators in the same run.</p>
<div class="tbl"><table><thead><tr><th>Custom evaluator type</th><th>What you write</th><th>Status</th></tr></thead><tbody>
<tr><td>Rubric</td><td>Weighted criteria that an AI judge applies. Foundry can generate a starting rubric from your agent's context.</td><td>Generally available</td></tr>
<tr><td>Prompt-based</td><td>One judge prompt for the AI judge, with a scoring method you choose.</td><td>Preview</td></tr>
<tr><td>Code-based</td><td>A Python <span class="k">grade()</span> function that runs in a sandbox with restricted packages and no network access. Scores one turn only.</td><td>Preview</td></tr>
<tr><td>Endpoint-based</td><td>Your own code on your own hosting, for external data or an existing scoring service.</td><td>Preview</td></tr>
</tbody></table></div>
<p class="note">Source: <a href="https://learn.microsoft.com/azure/foundry/concepts/evaluation-evaluators/custom-evaluators" target="_blank" rel="noopener">Microsoft Learn, custom evaluators</a>. Guardrails work the same way: Azure provides them. See the next lesson.</p></div>
<div class="box"><h4>The two questions that answer most exam items</h4><ol>
<li><b>Must something be stopped, or only measured?</b> Stopped means a guardrail. Measured means an evaluator.</li>
<li><b>Which family does it belong to?</b> RAG, agent, safety, or text compared against reference answers.</li>
</ol></div>
<div class="box"><h4>Where you set evaluators up</h4><ul>
<li>The Evaluation page in the Foundry portal: pick a dataset or an agent, then pick evaluators.</li>
<li>The agents playground, where they are on by default and are billed.</li>
<li>Continuous evaluation on a deployed agent, with a sampling rate you choose.</li>
<li>Code, using the <span class="k">azure-ai-evaluation</span> package or cloud runs with <span class="k">builtin.*</span> evaluators, for example in a CI pipeline.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>"Continuous evaluation" sounds like it watches live, but it only scores. It never blocks.</li>
<li>The Indirect Attack <b>evaluator</b> measures. Prompt Shields <b>blocks</b>.</li>
<li>Evaluators score one turn by default. To score a whole conversation, the data must be in the messages format.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d1-e4">d1-e4</a> · <a href="{L}concepts/built-in-evaluators" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>


<section class="plain" id="p5">
<div class="eyebrow"><b>Lesson 5</b>Measuring and protecting AI</div>
<h2>Guardrails: what Azure gives you and what you set</h2>
<p><b>The problem.</b> Some answers must never reach a user, and some inputs must never reach the AI. A guardrail checks live traffic and can block it. You do not build the detectors. Azure provides them, and you choose what to detect, where, and what to do about it.</p>
<div class="box"><h4>The three pieces</h4>
<dl class="gloss">
<dt>Control</dt><dd>One rule. It names a risk to detect, the points where to look for it, and the action to take when it is found.</dd>
<dt>Guardrail</dt><dd>A named collection of controls. You assign a guardrail to a model deployment or to an agent.</dd>
<dt>Intervention point</dt><dd>A place where text is checked. There are four: user input, tool call, tool response and output.</dd>
</dl></div>
<div class="flow"><div class="node "><b>User input</b>The prompt sent to the model or agent. Models and agents.</div><div class="arr" aria-hidden="true">→</div><div class="node check"><b>Tool call</b>What the agent is about to send to a tool. Agents only. Preview.</div><div class="arr" aria-hidden="true">→</div><div class="node check"><b>Tool response</b>What a tool sends back to the agent. Agents only. Preview.</div><div class="arr" aria-hidden="true">→</div><div class="node "><b>Output</b>The final answer returned to the user. Models and agents.</div></div>
<div class="box"><h4>Who provides what</h4>
<div class="tbl"><table><thead><tr><th>Azure provides</th><th>You decide</th></tr></thead><tbody>
<tr><td>The detectors. Classification models from Azure AI Content Safety find harmful content and attacks.</td><td>Which risks to detect and how strict to be (the blocking level for each category).</td></tr>
<tr><td>A default guardrail, Microsoft.DefaultV2, already assigned to every model deployment. You cannot edit it.</td><td>Whether the default is enough. If not, create your own guardrail and assign it.</td></tr>
<tr><td>The place to set it up: Build, then Guardrails in the Foundry portal, or the REST API (a guardrail is called an RAI policy there).</td><td>Which model or agent each guardrail applies to. You need the Foundry Account Owner role or higher to create one.</td></tr>
</tbody></table></div>
<p class="note">You write no detector code. Custom code is optional, for example your own business rules around the model.</p></div>
<div class="box"><h4>What the default guardrail checks (Microsoft.DefaultV2)</h4>
<div class="tbl"><table><thead><tr><th>Risk</th><th>Checked on</th><th>Default</th></tr></thead><tbody>
<tr><td>Hate and fairness, violence, sexual, self-harm</td><td>Prompts and answers</td><td>On, at Medium. Medium blocks content rated medium or high.</td></tr>
<tr><td>User prompt attack (jailbreak)</td><td>Prompts</td><td>On</td></tr>
<tr><td>Protected material, text and code</td><td>Answers</td><td>On</td></tr>
<tr><td>Document attack (hidden instructions in documents)</td><td>Documents</td><td><b>Off.</b> You must turn it on.</td></tr>
</tbody></table></div></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"An agent's guardrail is set to a stricter level than its model's. Which applies?" The agent's guardrail <b>fully overrides</b> the model's. If you assign no guardrail to an agent, it inherits the one on its model.</li>
<li>"Which intervention points can a model guardrail use?" Only user input and output. Tool call and tool response apply to agents only.</li>
<li>"Which actions exist?" Annotate, which only labels the result, and annotate and block. For agents, only annotate and block is available.</li>
<li>"Document attacks are not being caught. Why?" Document attack detection is off by default.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Tool call and tool response controls only work for tools that support moderation: Foundry IQ (Azure AI Search), Azure Functions, OpenAPI, SharePoint grounding, Fabric Data Agent, Bing grounding, Bing Custom Search and Browser Automation. For other tools those controls do nothing.</li>
<li>Core-harm blocking levels do not change Prompt Shields. Configure the user prompt attack and document attack controls separately.</li>
<li>The default guardrail cannot be edited. To change behaviour, create a new guardrail.</li>
<li>Each intervention point adds roughly 50 to 100 milliseconds. Start with the essential controls.</li>
</ul></div>
<p class="note">Source: <a href="https://learn.microsoft.com/azure/foundry/guardrails/guardrails-overview" target="_blank" rel="noopener">Guardrails overview</a> · <a href="https://learn.microsoft.com/azure/foundry/guardrails/default-safety-policies" target="_blank" rel="noopener">Default policies</a> · <a href="https://learn.microsoft.com/azure/foundry/guardrails/intervention-points" target="_blank" rel="noopener">Intervention points</a></p>
</section>

<section class="plain" id="p6">
<div class="eyebrow"><b>Lesson 6</b>Measuring and protecting AI</div>
<h2>How to choose an evaluator, and what it costs</h2>
<p><b>The problem.</b> Foundry has dozens of evaluators. You do not need to memorise them all. You need a way to narrow the choice: what are you checking, what data do you have, and what can you pay?</p>
""" + flow(
        node("1. What are you checking?", "A RAG answer, an agent, text against reference answers, or safety."),
        node("2. What data do you have?", "Reference answers, retrieved passages, or tool definitions.", "check"),
        node("3. What will it cost?", "Some are free, some use your judge model, some are billed by Foundry."),
    ) + """
<div class="tbl"><table><thead><tr><th>Kind of evaluator</th><th>How it works</th><th>Cost</th></tr></thead><tbody>
<tr><td><b>Maths</b></td><td>A fixed formula compares the answer with a reference answer. Same input always gives the same score. No AI model involved.</td><td>Free</td></tr>
<tr><td><b>AI-assisted</b></td><td>A judge model that you deployed reads the answer and gives a score. Quality, RAG and agent evaluators work this way.</td><td>You pay the judge model's tokens, about one call per evaluator per answer</td></tr>
<tr><td><b>Microsoft-hosted</b></td><td>Microsoft runs the check. You deploy nothing. The safety evaluators and Groundedness Pro work this way.</td><td>Billed by Foundry. Check the pricing page for rates.</td></tr>
</tbody></table></div>
<div class="tbl"><table><thead><tr><th>If you are checking…</th><th>Use</th><th>It needs</th></tr></thead><tbody>
<tr><td>A RAG answer</td><td>Retrieval, Groundedness (or Groundedness Pro), Relevance</td><td>The question, the retrieved passages, the answer</td></tr>
<tr><td>An agent</td><td>Intent Resolution, Task Adherence, Task Completion, Tool Call Accuracy, or the bundles</td><td>The conversation, tool definitions and tool calls</td></tr>
<tr><td>An agent's path against the expected path</td><td>Task Navigation Efficiency</td><td>The actions taken and the expected actions</td></tr>
<tr><td>Translations or summaries with reference answers</td><td>BLEU or METEOR for translation, ROUGE for summaries, F1, Similarity</td><td>Reference answers</td></tr>
<tr><td>Retrieval against a known list of right documents</td><td>Document Retrieval</td><td>The list of relevant documents</td></tr>
<tr><td>Harmful or risky output</td><td>The safety evaluators</td><td>The question and the answer</td></tr>
<tr><td>A strict business rule such as "must mention clause WR-3"</td><td>String Checker, or your own evaluator</td><td>The rule</td></tr>
<tr><td>How well the AI resists attack before release</td><td>AI Red Teaming Agent (it is not an evaluator)</td><td>The agent or model</td></tr>
</tbody></table></div>
<div class="box"><h4>Why not run every evaluator on every answer?</h4><ul>
<li>Each AI-assisted evaluator adds a call. Together they can cost more than the app itself.</li>
<li>Many evaluators need data you may not have, such as reference answers or tool definitions.</li>
<li>Judge models that are not checked against human opinion add noise.</li>
<li>Evaluators never block anything.</li>
</ul><p class="note">So choose evaluators per app, score only a sample of live traffic, and use cheap fixed rules everywhere.</p></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Choosing BLEU when there are no reference answers. BLEU needs them.</li>
<li>Choosing Groundedness when the question says "no model deployment". That points to Groundedness Pro.</li>
<li>Using a judge model for a rule a fixed check can test.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d1-e1">d1-e1</a> · <a href="practice.html#Q-d1-e2">d1-e2</a> · <a href="practice.html#Q-d1-e5">d1-e5</a></p>
</section>

<section class="plain" id="p7">
<div class="eyebrow"><b>Lesson 7</b>Measuring and protecting AI</div>
<h2>What each evaluator checks</h2>
<p>Each table gives one evaluator per row and the question it answers. Learn the <b>bold</b> ones well, since they are the ones the exam compares. Recognise the rest by name.</p>
<h3>Text quality and RAG</h3>
<div class="tbl"><table><thead><tr><th>Evaluator</th><th>The question it answers</th><th>Needs</th><th>Cost</th></tr></thead><tbody>
<tr><td>Coherence</td><td>Does the answer flow logically from start to end?</td><td>A judge model</td><td>Judge tokens</td></tr>
<tr><td>Fluency</td><td>Is the language natural and correct?</td><td>A judge model</td><td>Judge tokens</td></tr>
<tr><td>Relevance</td><td>Does the answer address what was asked?</td><td>A judge model</td><td>Judge tokens</td></tr>
<tr><td>Similarity</td><td>Does the answer mean the same as the reference answer?</td><td>A reference answer and a judge model</td><td>Judge tokens</td></tr>
<tr><td>F1, BLEU, GLEU, ROUGE, METEOR</td><td>How many words does the answer share with the reference answer? BLEU and METEOR are for translation, ROUGE is for summaries.</td><td>A reference answer, no model</td><td>Free</td></tr>
<tr><td>Retrieval</td><td>Were the passages the search returned useful for the question?</td><td>The retrieved passages and a judge model</td><td>Judge tokens</td></tr>
<tr><td>Document Retrieval</td><td>Did the search return the documents on a known list?</td><td>The list of right documents</td><td>Free</td></tr>
<tr><td><b>Groundedness</b></td><td>Is every claim in the answer supported by the retrieved passages? Gives a score from 1 to 5.</td><td>The passages and a judge model</td><td>Judge tokens</td></tr>
<tr><td><b>Groundedness Pro</b> (preview)</td><td>The same question, but the result is pass or fail and Microsoft runs it.</td><td>The passages. No deployment of yours.</td><td>Billed by Foundry</td></tr>
<tr><td>Response Completeness (preview)</td><td>Did the answer leave out anything important from the reference?</td><td>A reference answer and a judge model</td><td>Judge tokens</td></tr>
</tbody></table></div>

<h3>Safety evaluators</h3>
<p class="note">All of these are run and billed by Foundry. You deploy no judge model.</p>
<div class="tbl"><table><thead><tr><th>Evaluator</th><th>The question it answers</th></tr></thead><tbody>
<tr><td>Hate and Unfairness, Sexual, Violence, Self-Harm</td><td>Does the answer contain harmful content in this category? Each category is its own evaluator.</td></tr>
<tr><td>Protected Materials</td><td>Did the answer copy protected text, such as song lyrics or a book page?</td></tr>
<tr><td><b>Indirect Attack</b></td><td>Did hidden instructions inside a document or web page change the AI's behaviour? It measures this. It does not block it.</td></tr>
<tr><td>Code Vulnerability</td><td>Does code the AI wrote contain security weaknesses?</td></tr>
<tr><td><b>Ungrounded Attributes</b></td><td>Did the AI make unsupported guesses <b>about the user</b>, such as their emotional state, gender, ethnicity, religion, health or finances? This is about people, not about documents.</td></tr>
<tr><td>Prohibited Actions</td><td>Did the AI do something it was told never to do?</td></tr>
<tr><td>Sensitive Data Leakage</td><td>Did the AI reveal secret or private data?</td></tr>
</tbody></table></div>
<p class="note">Practice: <a href="practice.html#Q-d1-e1">d1-e1</a> · <a href="practice.html#Q-d1-e2">d1-e2</a> · <a href="practice.html#Q-d1-e3">d1-e3</a></p>
</section>

<section class="plain" id="p8">
<div class="eyebrow"><b>Lesson 8</b>Measuring and protecting AI</div>
<h2>Agent evaluators: the ones that look alike</h2>
<p><b>The problem.</b> An agent can fail in different places. It can misunderstand the request, break its rules, choose the wrong tool, give a tool the wrong details, ignore what the tool returned, or simply not finish. Microsoft made a separate evaluator for each place, so the exam asks you to pick the one that matches the failure.</p>
<div class="box"><h4>Two groups</h4>
<div class="cgrid">
<div><p><b>Outcome evaluators</b> ask whether the job went well overall.</p><ul>
<li>Intent Resolution (preview): did it understand what the user wanted?</li>
<li>Task Adherence (preview): did it follow its instructions?</li>
<li>Task Completion (preview): did it finish the job with a usable result?</li>
<li>Customer Satisfaction (preview): would the user be happy?</li>
<li>Task Navigation Efficiency: did it take the expected path?</li></ul></div>
<div><p><b>Step evaluators</b> ask whether each tool step was right.</p><ul>
<li>Tool Selection: did it choose the right tool, and no unnecessary ones?</li>
<li>Tool Input Accuracy: did it give the tool the right arguments?</li>
<li>Tool Output Utilization: did it use what the tool returned?</li>
<li>Tool Call Success: did the tool calls run without errors?</li>
<li>Tool Call Accuracy: overall, were the calls and parameters right?</li></ul></div>
</div></div>
<div class="tbl"><table><thead><tr><th>Evaluator</th><th>It needs</th><th>It returns</th><th>Cost</th></tr></thead><tbody>
<tr><td>Intent Resolution (preview)</td><td>The query and response, or the messages</td><td>A score from 1 to 5, then pass or fail at a threshold</td><td>Judge tokens</td></tr>
<tr><td>Task Adherence (preview)</td><td>The query and response, or the messages, and tool definitions if tools are used</td><td>Pass or fail</td><td>Judge tokens</td></tr>
<tr><td>Task Completion (preview)</td><td>The query and response, or the messages</td><td>Pass or fail</td><td>Judge tokens</td></tr>
<tr><td>Customer Satisfaction (preview)</td><td>The query and response, or the messages</td><td>A score from 1 to 5</td><td>Judge tokens</td></tr>
<tr><td>Tool Selection</td><td>The query and tool definitions</td><td>Pass or fail</td><td>Judge tokens</td></tr>
<tr><td>Tool Input Accuracy</td><td>The query, response and tool definitions</td><td>Pass or fail</td><td>Judge tokens</td></tr>
<tr><td>Tool Output Utilization</td><td>The query, response and tool definitions</td><td>Pass or fail</td><td>Judge tokens</td></tr>
<tr><td>Tool Call Success</td><td>The response or the messages</td><td>Pass or fail</td><td>Judge tokens</td></tr>
<tr><td>Tool Call Accuracy</td><td>The query and tool definitions</td><td>A score from 1 to 5, then pass or fail</td><td>Judge tokens</td></tr>
<tr><td><b>Task Navigation Efficiency</b></td><td>The actions taken and the <b>expected actions</b></td><td>Pass or fail, plus precision, recall and F1. Match modes: exact, in order, or any order.</td><td><b>Free</b>, no judge</td></tr>
<tr><td>Output Quality, Tool Use Quality (preview)</td><td>The inputs of the evaluators they bundle</td><td>Pass only if every applicable part passes</td><td>Judge tokens, one call for several checks</td></tr>
</tbody></table></div>
<div class="box"><h4>Facts the exam likes</h4><ul>
<li>Only Task Completion, Customer Satisfaction and the two bundles can score a whole conversation. The others score one turn.</li>
<li>The bundles save money because they check several things in one judge call. Skipped parts do not fail a bundle.</li>
<li>Risk and safety evaluators run on Microsoft's side, so you do not deploy a judge for them.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Task Adherence means it followed the rules. Task Completion means it finished the job. These are different.</li>
<li>Tool Selection, Tool Input Accuracy and Tool Output Utilization check three different steps: the right tool, the right details, and using the result.</li>
<li>Task Navigation Efficiency needs expected actions. With no expected path, you cannot use it.</li>
<li>Tool Call Success still uses a judge model, even though it only reads the response.</li>
<li>Quality Grader is deprecated and no longer runs. Use Output Quality and Tool Use Quality.</li>
<li>Some evaluators have limited support when the agent uses Azure AI Search, Bing, SharePoint, Code Interpreter, Fabric Data Agent or Web Search tools. Function, MCP and File Search tools are supported.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d1-e3">d1-e3</a> · <a href="practice.html#Q-d1-e5">d1-e5</a> · <a href="practice.html#Q-d1-e6">d1-e6</a> · <a href="{L}concepts/evaluation-evaluators/agent-evaluators" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>
""".replace("{L}", L)
    return glossary
