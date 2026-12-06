"""Plain-language lessons for Domain 1, second batch: private networking (ops3) and Content Safety settings (ops4).
Same rules as d1_plain.py: full sentences, every term defined before use, no analogies, no arrow chains in prose.
Facts were checked against Microsoft Learn (pages are linked at the end of each lesson)."""
from d1_plain import node, flow, L  # noqa: F401

NET = "https://learn.microsoft.com/azure/foundry/how-to/configure-private-link"
AGENT_NET = "https://learn.microsoft.com/azure/foundry/agents/how-to/virtual-networks"
MANAGED = "https://learn.microsoft.com/azure/foundry/how-to/managed-virtual-network"
AUTH = "https://learn.microsoft.com/azure/foundry/concepts/authentication-authorization-foundry"
SEV = "https://learn.microsoft.com/azure/foundry/openai/concepts/content-filter-severity-levels"
HOWTO = "https://learn.microsoft.com/azure/foundry/guardrails/how-to-create-guardrails"
OVERVIEW = "https://learn.microsoft.com/azure/foundry/guardrails/guardrails-overview"
SHIELDS = "https://learn.microsoft.com/azure/foundry/openai/concepts/content-filter-prompt-shields"
PROT = "https://learn.microsoft.com/azure/foundry/openai/concepts/content-filter-protected-material"
GROUND = "https://learn.microsoft.com/azure/foundry/openai/concepts/content-filter-groundedness"
BLOCK = "https://learn.microsoft.com/azure/foundry/openai/how-to/use-blocklists"
CUSTOM = "https://learn.microsoft.com/azure/ai-services/content-safety/how-to/custom-categories-rapid"


def a(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'


def html():
    net = """
<section class="plain" id="ops3">
<div class="eyebrow"><b>Extra lesson C · Security</b>Plan and manage</div>
<h2>Private networking and keyless access, from end to end</h2>
<p><b>The problem.</b> By default a Foundry resource can be reached over the public internet. Many organisations require that traffic to Foundry, and the traffic Foundry sends to your data, never uses the public internet, and that nobody stores a secret key in code. Foundry handles this in three separate places, and each place has its own setting. The exam asks you to match a requirement to the right place.</p>

<div class="box"><h4>Words used in this lesson</h4>
<dl class="gloss">
<dt>Virtual network (VNet)</dt><dd>A private network that you create in Azure. Resources inside it talk to each other using private addresses.</dd>
<dt>Subnet</dt><dd>A section of a virtual network with its own range of private addresses.</dd>
<dt>Private endpoint</dt><dd>A network interface with a private address inside your subnet. It connects to one Azure service through Azure Private Link, so traffic to that service stays on private addresses.</dd>
<dt>Public network access</dt><dd>A setting on a resource that decides whether it accepts connections from the public internet. Foundry calls it the PNA flag.</dd>
<dt>Private DNS zone</dt><dd>A set of name records that only your virtual network can see. It makes the normal name of a service resolve to the private endpoint's private address.</dd>
<dt>Network injection (VNet injection)</dt><dd>Placing the part of Foundry Agent Service that runs your agents into a subnet that you own, so the agents' outbound traffic uses your network.</dd>
<dt>Delegated subnet</dt><dd>A subnet that you have handed to one Azure service to manage. For Foundry agents, the delegation is to <span class="k">Microsoft.App/environments</span>.</dd>
<dt>Capability host</dt><dd>The Foundry setting that tells Agent Service which Storage, Search and Cosmos DB resources to use for agent data. Tools that call endpoints outside Foundry through your network need one at project level.</dd>
<dt>Keyless access</dt><dd>Signing in with a Microsoft Entra ID token instead of an API key, so no secret is stored.</dd>
</dl></div>

<h3>Three places to isolate</h3>
<div class="tbl"><table><thead><tr><th>Direction</th><th>What it protects</th><th>What you set</th></tr></thead><tbody>
<tr><td><b>Inbound</b></td><td>People and apps reaching the Foundry resource and its projects</td><td>The public network access flag, plus a private endpoint on the Foundry resource</td></tr>
<tr><td><b>Outbound from the Foundry resource</b></td><td>Foundry reaching other Azure services such as Storage, Key Vault, Container Registry and monitoring</td><td>Private Link to those services</td></tr>
<tr><td><b>Outbound from the agent client</b></td><td>Your agents reaching private data sources, Azure services and approved internet endpoints</td><td>Network injection into your own subnet, or the managed virtual network</td></tr>
</tbody></table></div>

<div class="box"><h4>Picture 1. How traffic reaches Foundry privately (inbound)</h4>
""" + flow(
        node("Client in your network", "A virtual machine in the virtual network, or an on-premises machine connected by VPN or ExpressRoute."),
        node("Private DNS", "The Foundry name resolves to the private address of the private endpoint.", "check"),
        node("Private endpoint", "Sits in your subnet. Must be in the Approved state to carry traffic."),
        node("Foundry resource and projects", "Public network access is Disabled, so the public address refuses the call.", "n5"),
    ) + """
<p class="note">The client uses the same connection string as before. Only the name resolution changes. From outside the virtual network, the same name still resolves to the public address, which is why Disabled matters.</p></div>

<div class="box"><h4>Public network access: the three choices</h4>
<div class="tbl"><table><thead><tr><th>Setting</th><th>Who can connect</th></tr></thead><tbody>
<tr><td>Disabled, with a private endpoint</td><td>Only clients that reach the private endpoint</td></tr>
<tr><td>Enabled from selected IP addresses (Selected networks)</td><td>Only the IP addresses and virtual networks that you list</td></tr>
<tr><td>Enabled from all networks</td><td>Anyone who can reach the internet address, subject to authentication</td></tr>
</tbody></table></div></div>

<div class="box"><h4>Picture 2. How the project identity reaches Storage, Search and Cosmos DB (outbound from agents)</h4>
""" + flow(
        node("Agent run", "Starts in Foundry Agent Service."),
        node("Agent client in your delegated subnet", "Delegated to Microsoft.App/environments. At least /27.", "n3"),
        node("Private endpoints", "One each for Storage, Search and Cosmos DB. You create these yourself.", "check"),
        node("Storage, Search, Cosmos DB", "Public network access Disabled. The project identity needs a data role on each.", "n5"),
    ) + """
<p class="note">Two checks happen on this path, the same two you met in the identity lessons above. The network path must exist, and the project's managed identity must hold the data role. A missing private endpoint gives a connection failure. A missing role gives a 403 error. See the identity lesson on the two checks.</p></div>

<div class="box"><h4>Two ways to isolate agent outbound traffic</h4>
<div class="tbl"><table><thead><tr><th></th><th>Your own virtual network (Standard setup with private networking)</th><th>Managed virtual network</th></tr></thead><tbody>
<tr><td><b>Who owns the network</b></td><td>You. You supply a delegated subnet.</td><td>Microsoft. It is created in the Microsoft tenant, and you do not see its subnet or interfaces.</td></tr>
<tr><td><b>Subnet rules</b></td><td>Delegated to Microsoft.App/environments, size /27 or larger, in the same region as the Foundry resource, and not shared with another Foundry resource</td><td>None for you to manage</td></tr>
<tr><td><b>Outbound modes</b></td><td>You control routes and can bring your own firewall</td><td>Allow internet outbound, or Allow only approved outbound. You cannot bring your own firewall.</td></tr>
<tr><td><b>Where you create it</b></td><td>Azure portal, Bicep or Terraform templates</td><td>Not in the Azure portal. Use the Azure CLI, <span class="k">az rest</span>, or Bicep or Terraform. The <span class="k">az cognitiveservices account managed-network</span> command group is in preview.</td></tr>
<tr><td><b>Can it be added later?</b></td><td>No. Network injection is set when the account is created. You must redeploy.</td><td>No upgrade path from a custom network. After you enable it you cannot disable it.</td></tr>
</tbody></table></div>
<p class="note">In Standard setup you bring your own Storage account, Search resource and Cosmos DB account, so that all agent data stays in your tenant. The portal does not create their private endpoints for you.</p></div>

<h3>Keyless access and managed identity</h3>
<p>There are two kinds of managed identity. A system-assigned identity belongs to one Azure resource and is managed by the platform. A user-assigned identity is a separate object that you attach to more than one resource. Both give a resource a way to sign in with no stored secret. For people and apps that call Foundry, use Microsoft Entra ID tokens. The token audience is <span class="k">https://ai.azure.com/.default</span>, and the Foundry resource needs a custom subdomain, because token authentication requires one. The agents service and evaluations do not accept API keys at all. Once every caller uses tokens, remove key authentication, and you can disable local authentication in your deployment templates.</p>
<div class="box"><h4>How the pieces fit with the roles you already know</h4>
<div class="tbl"><table><thead><tr><th>Layer</th><th>Question it answers</th><th>What you use</th></tr></thead><tbody>
<tr><td>Network</td><td>Can this traffic reach the service at all?</td><td>Public network access, private endpoint, private DNS, delegated subnet</td></tr>
<tr><td>Identity</td><td>Who is calling, without a secret?</td><td>Entra ID token, managed identity</td></tr>
<tr><td>Authorization</td><td>What may this identity do, and where?</td><td>Foundry roles at project scope for people and apps, data roles on Storage and Search for the project identity</td></tr>
</tbody></table></div>
<p class="note">All three layers must pass. A private endpoint does not grant a role, and a role does not open a network path.</p></div>

<div class="box"><h4>Who provides what and what you set</h4>
<div class="tbl"><table><thead><tr><th>Azure provides</th><th>You set</th></tr></thead><tbody>
<tr><td>Private Link, and the private DNS zones that match the privatelink names (for Foundry: <span class="k">privatelink.cognitiveservices.azure.com</span>, <span class="k">privatelink.openai.azure.com</span> and <span class="k">privatelink.services.ai.azure.com</span>)</td><td>Create the private endpoint, link the DNS zone to your virtual network, and set public network access. With a custom DNS server, forward the privatelink names to Azure DNS at 168.63.129.16.</td></tr>
<tr><td>The agent container platform that is injected into your subnet, or the managed virtual network</td><td>Choose one, supply the delegated subnet if it is your own, and create private endpoints to Storage, Search and Cosmos DB</td></tr>
<tr><td>Managed identities and Entra ID tokens</td><td>Assign roles, remove keys, and give the Foundry account's managed identity the Azure AI Enterprise Network Connection Approver role when you use the managed virtual network</td></tr>
</tbody></table></div>
<p class="note">To create a private endpoint you need Network Contributor on the virtual network. To approve the connection you need Contributor or Owner on the Foundry resource. Without that, the connection stays in the Pending state.</p></div>

<div class="box"><h4>What the exam asks</h4><ul>
<li>"All access to the Foundry resource must use private addresses only. What do you configure?" Create a private endpoint for the Foundry resource and set public network access to Disabled.</li>
<li>"A project's agents must reach private Storage and Search with no public egress. What do you deploy?" Standard setup with private networking: your own virtual network with a subnet delegated to Microsoft.App/environments (at least /27), your own Storage, Search and Cosmos DB, and private endpoints to each.</li>
<li>"Your team does not want to run a virtual network for agents. Which option fits?" The managed virtual network, created with the Azure CLI, <span class="k">az rest</span> or a template, not the Azure portal.</li>
<li>"After a private endpoint is added, a developer gets 403 from inside the network, and DNS resolves to the private address. What is missing?" A Foundry role such as Foundry User. The network path is working, so authorization is the problem.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Removing a private endpoint does not make the resource public. Public access is a separate setting, and enabling it does not remove existing private endpoints.</li>
<li>A private endpoint on the Foundry resource secures inbound traffic only. Outbound agent traffic needs network injection or the managed virtual network.</li>
<li>You cannot add network injection to an existing Foundry resource, and you cannot change the delegated subnet. Plan before you create the account.</li>
<li>Some agent tools use public endpoints even in an isolated setup: Bing Grounding, Web search and SharePoint grounding. Fabric Data Agent, Logic Apps, Computer Use and Image Generation are not supported behind a virtual network at the time of writing.</li>
<li>Do not place private endpoints in 192.168.0.0/24 for hosted agents, because it overlaps an internal sandbox network. Do not use 172.17.0.0/16 for the virtual network, because Docker reserves it.</li>
<li>If DNS returns a public address from inside the network, the private DNS zone is missing or not linked to the virtual network.</li>
</ul></div>
<p class="note">Sources: """ + a(NET, "Configure network isolation") + " · " + a(AGENT_NET, "Private networking for Agent Service") + " · " + a(MANAGED, "Managed virtual network") + " · " + a(AUTH, "Authentication and authorization") + """</p>
</section>
"""

    cs = """
<section class="plain" id="ops4">
<div class="eyebrow"><b>Extra lesson D · Content Safety</b>Plan and manage</div>
<h2>Content Safety settings inside a guardrail</h2>
<p><b>The problem.</b> The guardrails lesson above showed what a guardrail is and which default Azure applies. This lesson covers the settings you change inside a guardrail: how strict each harm category is, which action to take, your own banned terms, and how to prove the result. Azure AI Content Safety supplies the detectors, and Foundry guardrails apply them to live traffic.</p>

<div class="box"><h4>Words used in this lesson</h4>
<dl class="gloss">
<dt>Harm category</dt><dd>One kind of harmful content that Content Safety classifies: hate, sexual, violence and self-harm.</dd>
<dt>Severity level</dt><dd>The rating the classifier gives to a piece of text for a harm category. There are four: Safe, Low, Medium and High.</dd>
<dt>Blocking level</dt><dd>The setting you choose for a category. It decides which severity levels are blocked.</dd>
<dt>Annotation</dt><dd>A label returned with the response that records what a control found, such as the category, the severity and whether it was filtered.</dd>
<dt>Blocklist</dt><dd>A list of terms that you supply. Text that contains a listed term is flagged.</dd>
<dt>Prompt Shields</dt><dd>The detectors for attacks on the model: user prompt attacks and document attacks.</dd>
</dl></div>

<h3>Severity levels and blocking levels are different things</h3>
<p>The classifier first rates the text. Your blocking level then decides what happens to that rating. Changing the blocking level never changes the rating. It only changes which ratings are blocked.</p>
<div class="tbl"><table><thead><tr><th>Severity the text receives</th><th>What it means</th></tr></thead><tbody>
<tr><td><b>Safe</b></td><td>No harmful material detected. It is annotated but never filtered.</td></tr>
<tr><td><b>Low</b></td><td>Mild harmful material, such as prejudiced views, mild depictions in fictional contexts, or personal experiences.</td></tr>
<tr><td><b>Medium</b></td><td>Moderate harmful material, such as graphic depictions, bullying, or content that promotes harmful acts.</td></tr>
<tr><td><b>High</b></td><td>Severe harmful material, such as extremist content, explicit depictions, or content that endorses serious harm.</td></tr>
</tbody></table></div>
<div class="tbl"><table><thead><tr><th>Blocking level you choose</th><th>What is blocked</th><th>Who can use it</th></tr></thead><tbody>
<tr><td><b>Off</b></td><td>Nothing is blocked. Annotations can still be returned, depending on the configuration.</td><td>For inputs, all customers. For outputs, only customers approved for modified guardrails.</td></tr>
<tr><td><b>Low</b></td><td>High only. Least restrictive.</td><td>All customers</td></tr>
<tr><td><b>Medium</b></td><td>Medium and High. This is the default.</td><td>All customers</td></tr>
<tr><td><b>High</b></td><td>Low, Medium and High. Most restrictive.</td><td>All customers</td></tr>
</tbody></table></div>
<p class="note">The names are easy to misread. A blocking level of Low is the loosest setting, because it blocks only the most severe content. A blocking level of High is the strictest.</p>

<div class="box"><h4>Picture. The path of one request through a guardrail control</h4>
""" + flow(
        node("Text at an intervention point", "For example the user input or the model output."),
        node("Classifier rates it", "Safe, Low, Medium or High for each category.", "check"),
        node("Compare with blocking level", "Is the rating at or above the level that you set?", "check"),
        node("Annotate only", "Result is returned with the label. The filtered value stays false."),
        node("Annotate and block", "Blocked input returns an error. Blocked output can return a filtered completion.", "n5"),
    ) + """
<p class="note">Safe content skips the block step at every blocking level. The last two boxes are the two actions you can pick for a control.</p></div>

<h3>Actions: annotate or annotate and block</h3>
<div class="tbl"><table><thead><tr><th>Action</th><th>What happens</th><th>Notes</th></tr></thead><tbody>
<tr><td><b>Annotate</b></td><td>The control returns its result, for example a severity or a detection, and the content passes. The filtered value is false.</td><td>For the four harm categories on outputs, annotation-only needs approval for modified guardrails. That approval is not needed to turn user prompt attack or document attack detection on or off.</td></tr>
<tr><td><b>Annotate and block</b></td><td>The control returns its result and also stops the content.</td><td>For agents, this is the only action available, as the guardrails lesson above says.</td></tr>
</tbody></table></div>

<h3>Choosing a setting for each control</h3>
<div class="tbl"><table><thead><tr><th>Control</th><th>Checked where</th><th>What you configure</th><th>Status and limits</th></tr></thead><tbody>
<tr><td><b>Hate, sexual, violence, self-harm</b></td><td>Prompts and answers</td><td>A blocking level for each category and each intervention point</td><td>You cannot delete these controls on user input and output. You edit them by adding the same risk again and confirming the override.</td></tr>
<tr><td><b>User prompt attack</b> (Prompt Shields)</td><td>User input only</td><td>On or off, and the action. There is no severity.</td><td>On by default. Detects attempts to change the system rules, embed a fake conversation, role-play another persona, or use encoding.</td></tr>
<tr><td><b>Document attack</b> (Prompt Shields)</td><td>Document content in user input. For agents, also tool responses of supported tools (preview).</td><td>On or off, the action, and a Spotlighting switch</td><td>Off by default. For models, the document must be wrapped in the documents delimiter so the service can tell it from the user's own words.</td></tr>
<tr><td><b>Spotlighting</b> (preview)</td><td>Document content</td><td>A switch inside the document attack control</td><td>Off by default. Models through the Chat Completions API only, not agents. It encodes documents in base-64, which raises token use and can push a large document over the input limit.</td></tr>
<tr><td><b>Protected material, text and code</b></td><td>Answers</td><td>On or off, and the action</td><td>English only. Text covers recipes, selected web content, news and song lyrics. Code matches public GitHub repositories, but the index is current only through 6 April 2023.</td></tr>
<tr><td><b>Groundedness</b> (preview)</td><td>Answers, checked against the documents in the prompt</td><td>On or off, and the action</td><td>Models only, not agents. English is the supported language. It retires on 30 April 2027.</td></tr>
<tr><td><b>Blocklist</b></td><td>Input, output or both</td><td>Which blocklists to attach</td><td>See below.</td></tr>
</tbody></table></div>

<h3>How Prompt Shields settings differ from the harm categories</h3>
<ul>
<li>Harm categories use a blocking level. Prompt Shields use an on or off setting with an action. The blocking level of the harm categories does not change Prompt Shields, so configure and test them separately.</li>
<li>When you enable blocking, an input that is classified as an attack is blocked before the model processes it.</li>
<li>Prompt Shields do not judge whether content is harmful, accurate or grounded. Use the other controls for those risks.</li>
<li>Send only untrusted content for scanning, which means the user's message and third-party documents. Do not send your own system prompt, because its rules and examples can look like attacks and cause false positives. Put the system prompt in the system role message.</li>
<li>The detectors are mainly trained and tested on English. Test every language that your app uses.</li>
</ul>

<h3>Groundedness and protected material</h3>
<div class="tbl"><table><thead><tr><th></th><th>Protected material</th><th>Groundedness detection</th></tr></thead><tbody>
<tr><td><b>Question it answers</b></td><td>Does the answer copy known copyrighted text or code?</td><td>Is the answer supported by the source documents that the app supplied?</td></tr>
<tr><td><b>Needs</b></td><td>Only the answer</td><td>The source documents in the prompt, formatted with the documents delimiter</td></tr>
<tr><td><b>Annotation returned</b></td><td>detected and filtered. For code, also a citation URL and the repository license.</td><td>detected and filtered, with details of the ungrounded part when the action is annotate</td></tr>
<tr><td><b>Applies to agents?</b></td><td>Yes</td><td>No. Preview, models only.</td></tr>
<tr><td><b>Status</b></td><td>Part of the default guardrail</td><td>Preview. Retires on 30 April 2027, after which Learn suggests evaluation tooling or your own grounding check.</td></tr>
</tbody></table></div>
<p class="note">When your app shows AI-written code, Learn recommends also showing the citation from the annotation. Complying with the cited license may be required for the Customer Copyright Commitment to apply. Do not confuse the groundedness control, which can block live traffic, with the Groundedness evaluators in the earlier lessons, which only score.</p>

<h3>Blocklists and custom categories</h3>
<div class="tbl"><table><thead><tr><th></th><th>Blocklist</th><th>Custom categories</th></tr></thead><tbody>
<tr><td><b>Use it for</b></td><td>Exact terms and phrases, such as competitor names or internal project names</td><td>A topic that you define yourself, found by meaning rather than exact words</td></tr>
<tr><td><b>How you create it</b></td><td>Build a blocklist on the Guardrails page, add terms by hand or upload a .csv file, then attach it to input, output or both. Terms can be exact matches or regular expressions.</td><td>In Content Safety, standard mode: you name the category, describe it, and connect a blob storage container of training text, then train. The rapid mode defines an incident from a few examples.</td></tr>
<tr><td><b>Limits and status</b></td><td>Up to 10,000 terms in one blocklist, and you can attach several blocklists to one filter. New terms can take up to 5 minutes to apply. Blocklist support is limited to Azure OpenAI models. Microsoft also supplies a prebuilt English profanity blocklist.</td><td>Standard mode is preview. The rapid API is preview and retires on 30 April 2027. For text, Learn points to blocklists for exact matching or to custom text classification instead.</td></tr>
</tbody></table></div>

<h3>How to test a guardrail</h3>
<ol>
<li>Assign the guardrail to a model or agent. Use a non-production one, because assignment changes safety behaviour immediately.</li>
<li>In Foundry, choose Build, then Guardrails, select the guardrail's row, and select Try in Playground. If the button is missing, the guardrail is not yet assigned to anything.</li>
<li>Send test messages. When a control set to annotate and block fires, the chat shows which risk was detected and at which intervention point.</li>
<li>Include text that should pass and text that should be blocked. Review both the unwanted blocks and the harmful content that got through, and repeat after every change.</li>
<li>To test one guardrail on a single call, send its name in the <span class="k">x-policy-id</span> request header. That overrides the deployment's guardrail for that call. It does not work for image input, where the default guardrail is used.</li>
</ol>
<p class="note">Blocklists and custom categories can also be tried on the Content Safety Try it out page, which reports blocklist matches in a separate results panel.</p>

<div class="box"><h4>Who provides what and what you set</h4>
<div class="tbl"><table><thead><tr><th>Azure provides</th><th>You set</th></tr></thead><tbody>
<tr><td>The classifiers for harm categories, Prompt Shields, protected material and groundedness, and the prebuilt profanity blocklist</td><td>Blocking level per category, the action per control, and which intervention points to use</td></tr>
<tr><td>The annotations returned in each response</td><td>What your app does with them, for example showing the code citation</td></tr>
<tr><td>The playground and the Guardrails page for testing</td><td>Your own blocklist terms, your custom categories and their training text, and the test cases that represent your workload</td></tr>
</tbody></table></div>
<p class="note">Creating or editing a guardrail needs the Foundry Account Owner role or higher. Each intervention point adds roughly 50 to 100 milliseconds, so begin with the essential controls.</p></div>

<div class="box"><h4>What the exam asks</h4><ul>
<li>"Violence is set to a blocking level of Low. A reply is rated Medium for violence. What happens?" It is allowed, because Low blocks only High. The rating stays Medium in the annotation.</li>
<li>"You must stop answers that mention a competitor's product name. Which control?" A blocklist with the term, attached to the output.</li>
<li>"You raised the Hate blocking level to High, but hidden instructions in uploaded documents still get through. Why?" Prompt Shields are separate. Enable the document attack control and, if needed, Spotlighting, and configure them on their own.</li>
<li>"Your team wants to log risky content without blocking it, but the category is violence on outputs. What is needed?" The annotate action, which for the four harm categories on outputs requires approval for modified guardrails.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Reading a blocking level of Low as strict. Low is the least restrictive, and High is the most restrictive.</li>
<li>Expecting Safe content to be blocked. It never is, at any level.</li>
<li>Expecting a higher blocking level to guarantee that all harmful content is stopped. Classifiers can miss content or flag harmless content, so always test with your own examples.</li>
<li>Sending your system prompt to Prompt Shields, which causes false positives.</li>
<li>Relying on groundedness or Spotlighting for agents. Both are models only, and the groundedness control retires on 30 April 2027.</li>
<li>Building new work on the custom categories rapid API, which retires on 30 April 2027.</li>
<li>Expecting a new blocklist term to work at once. Allow up to 5 minutes.</li>
</ul></div>
<p class="note">Sources: """ + a(SEV, "Harm categories and severity levels") + " · " + a(OVERVIEW, "Guardrails overview") + " · " + a(HOWTO, "Configure guardrails") + " · " + a(SHIELDS, "Prompt Shields") + " · " + a(PROT, "Protected material") + " · " + a(GROUND, "Groundedness detection") + " · " + a(BLOCK, "Blocklists") + " · " + a(CUSTOM, "Custom categories (rapid)") + """</p>
</section>
"""
    return net + cs
