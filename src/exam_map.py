"""One page: which services each AI-103 skill area uses, and the Foundry concept checklist.
Skill areas and weights are from the official study guide (skills measured as of 16 April 2026)."""

SRC = "https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103"

# area, weight, how much is Foundry, main services, supporting services
AREAS = [
    ("Plan and manage", "25–30%", "Most of it",
     "Microsoft Foundry (projects, models, deployments, Agent Service, evaluations, guardrails), Azure AI Search",
     "Microsoft Entra ID (managed identity, roles), Azure Key Vault, private endpoints and virtual networks, Azure Monitor and Application Insights, Azure Storage, Azure Cosmos DB, GitHub Actions or Azure DevOps, Bicep"),
    ("Generative AI and agents", "30–35%", "Almost all of it",
     "Foundry Models (including Azure OpenAI), Foundry Agent Service, Foundry SDKs, Microsoft Agent Framework, Foundry IQ, Azure AI Search",
     "Azure Content Understanding, Azure Functions, Logic Apps, Application Insights"),
    ("Computer vision", "10–15%", "Partly: models and Content Understanding",
     "Image and video generation models in Foundry, multimodal models, Azure Content Understanding",
     "Azure AI Content Safety, Azure AI Vision, Azure AI Video Indexer, Azure Storage"),
    ("Text analysis", "10–15%", "Partly: language models and Foundry Tools",
     "Language models in Foundry, Azure Language, Azure Translator, Azure Speech",
     "Azure AI Content Safety"),
    ("Information extraction", "10–15%", "Less: Search and Content Understanding matter most",
     "Azure AI Search, Azure Content Understanding, Azure Document Intelligence",
     "Azure Storage (Blob), embedding models in Foundry, Azure Functions for custom skills"),
]

GROUPS = [
    ("Foundry building blocks", [
        "Foundry resource, projects, and how they relate",
        "Connections to other services, such as Search, Storage and Application Insights",
        "Foundry Tools (Speech, Language, Translator, Vision, Content Understanding)",
        "Endpoints, SDKs, and connecting an application to a project",
        "Basic and standard agent setup, including bringing your own storage and search"]),
    ("Models", [
        "Model catalog and benchmarks",
        "Choosing a model: large, small, multimodal, code, embedding, image and video",
        "Deployment types: Global, Data Zone, Regional, Provisioned (PTU), Batch, Developer",
        "Model versions, upgrade policy and retirement",
        "Model router",
        "Model parameters such as temperature, top_p, max tokens and reasoning effort",
        "Prompt engineering and structured JSON output",
        "Fine-tuning compared with retrieval-augmented generation (RAG) and prompting"]),
    ("Generative apps", [
        "Responses API and Chat Completions",
        "RAG, grounding and embeddings",
        "Foundry IQ and knowledge bases",
        "Multistep pipelines, reflection and self-critique",
        "Combining several models, or a model with a rules engine"]),
    ("Agents", [
        "Foundry Agent Service and agent types (prompt agents, hosted agents)",
        "Agent instructions, role and goals",
        "Conversations, state and memory",
        "Built-in tools: file search, code interpreter, web search, AI Search",
        "Custom tools: function calling, OpenAPI, Model Context Protocol (MCP), agent-to-agent (A2A)",
        "Tool authentication and tool-access control",
        "Multi-agent orchestration and workflows",
        "Human approval and autonomy levels",
        "Publishing and versioning agents"]),
    ("Evaluation and monitoring", [
        "Quality evaluators: groundedness, relevance, coherence, fluency",
        "Safety evaluators and red teaming",
        "Agent evaluators: intent resolution, tool call accuracy, task adherence",
        "Tracing with OpenTelemetry and Application Insights",
        "Token use, latency, cost, drift and continuous evaluation",
        "Error analysis for agents"]),
    ("Responsible AI", [
        "Guardrails and content filters, with severity levels",
        "Prompt Shields for direct and indirect prompt injection",
        "Groundedness detection, protected material and custom blocklists",
        "Audit trails, provenance metadata and approval workflows"]),
    ("Images, video and multimodal", [
        "Image generation from text prompts and reference images",
        "Image editing: inpainting, mask-based and prompt-driven edits",
        "Video generation and editing, and generation controls",
        "Captions, alt text and questions about images and video",
        "Unsafe visual content, hidden instructions in image text, watermarks and brand rules"]),
    ("Security and operations", [
        "Managed identity and keyless authentication",
        "Foundry role-based access roles",
        "Private networking",
        "Quotas, rate limits (TPM and RPM), scaling and handling error 429",
        "Cost management",
        "CI/CD pipelines and infrastructure as code"]),
]


# service, topics to learn, where it is examined
TOPICS = [
    ("1. Microsoft Foundry", [
        "Resources, projects and connections",
        "Model choice and deployment types",
        "Agents, tools, memory and multi-agent orchestration",
        "RAG and Foundry IQ",
        "Evaluators, tracing and monitoring",
        "Guardrails and responsible AI",
        "Roles, managed identity, private networking, quotas and cost",
        "Image and video generation: text and reference images, inpainting and mask edits, video editing, generation controls",
        "Multimodal understanding: captions, alt text, questions about images and video, hidden instructions in image text",
        "SDK code in Python: Foundry SDK, Responses API, Azure Identity, Agent Framework basics"], "All five areas"),
    ("2. Azure AI Search", [
        "Index design: fields and their attributes",
        "Data sources, indexers and schedules",
        "Skillsets: built-in and custom skills, including OCR",
        "Chunking and integrated vectorization",
        "Keyword, vector, hybrid and semantic search",
        "Filters, scoring profiles and relevance",
        "Knowledge store, knowledge bases and agentic retrieval",
        "Security, scaling and index health"], "Plan and manage, agents, information extraction"),
    ("3. Content Understanding", [
        "Analyzers: prebuilt and custom",
        "Field schemas: extract, classify and generate",
        "Documents, images, audio and video",
        "OCR and layout analysis",
        "Structured and markdown output for RAG and agents",
        "Single-task and pro mode pipelines",
        "Confidence scores and grounding to the source",
        "When to use Document Intelligence instead"], "Information extraction, computer vision"),
    ("4. Speech", [
        "Speech to text: real-time, fast and batch",
        "Text to speech, voices and SSML",
        "Custom speech models and phrase lists",
        "Speech translation",
        "Speech as a way to talk to an agent (Voice Live)",
        "Reasoning over audio with multimodal models"], "Text analysis"),
    ("5. Content Safety", [
        "Harm categories and severity levels",
        "Text and image moderation",
        "Prompt Shields for direct and indirect attacks",
        "Groundedness detection",
        "Protected material detection",
        "Custom categories and blocklists",
        "How these appear as guardrails in Foundry"], "Plan and manage, computer vision, text analysis"),
]


# extra items that do not sit inside the five services
EXTRAS = [
    ("Azure Translator", "Text and document translation, custom translation, when to use a language model instead", "Medium"),
    ("Azure Language", "Entities, sentiment, summaries, sensitive data (PII), and when to use a prompt instead", "Medium"),
    ("Azure Document Intelligence", "Prebuilt, layout and custom models", "Medium to low"),
    ("Supporting services", "Entra roles, Key Vault, private endpoints, Application Insights, CI/CD, mostly how they connect to Foundry", "Medium"),
]


def body():
    areas = "".join(f"<tr><td><b>{a}</b><br>{w}</td><td>{m}</td><td>{s}</td><td>{f}</td></tr>" for a, w, f, m, s in AREAS)
    topics = "".join(f"<tr><td><b>{name}</b></td><td><ul>{''.join(f'<li>{t}</li>' for t in items)}</ul></td><td>{where}</td></tr>" for name, items, where in TOPICS)
    extras = "".join(f"<tr><td><b>{a}</b></td><td>{t}</td><td>{pr}</td></tr>" for a, t, pr in EXTRAS)
    groups, n = "", 1
    for i, (title, items) in enumerate(GROUPS, 1):
        lis = "".join(f"<li>{x}</li>" for x in items)
        groups += f'<h3>{i}. {title}</h3><ol start="{n}">{lis}</ol>'
        n += len(items)
    return f'''<div class="eyebrow"><b>Start here</b>What to learn</div>
<h1>The <span>services</span> and concepts to learn</h1>
<p class="lede">Which services each skill area uses, and a checklist of Microsoft Foundry concepts. <em>Foundry is the largest part of the exam.</em></p>

<section class="plain">
<h2>Services by skill area</h2>
<div class="tbl"><table><thead><tr><th>Skill area</th><th>Main services</th><th>Supporting services</th><th>How much is Foundry</th></tr></thead><tbody>{areas}</tbody></table></div>
<p class="note">Skill areas and weights are from the <a href="{SRC}" target="_blank" rel="noopener">official AI-103 study guide</a> (skills measured as of 16 April 2026). The guide does not name a service for every skill, so some of this mapping is our reading of it.</p>
<div class="box"><h4>How to spend your study time</h4><ul>
<li>The first two areas add up to 55–65% of the exam, and Foundry is behind most of both. Spend about half your time on Foundry.</li>
<li>Study these in depth, in this order: Microsoft Foundry, Azure AI Search, Content Understanding, Speech, Content Safety.</li>
<li>For supporting services, learn how they connect to an AI solution, such as which identity and role lets Foundry call AI Search.</li>
</ul></div>
</section>

<section class="plain">
<h2>The five services to study in depth</h2>
<div class="tbl"><table><thead><tr><th>Service</th><th>Topics to learn</th><th>Where it is examined</th></tr></thead><tbody>{topics}</tbody></table></div>
</section>

<section class="plain">
<h2>Extra items outside the five services</h2>
<p>The five services cover most of the exam, but not all of it. Learn these as well.</p>
<div class="tbl"><table><thead><tr><th>Extra item</th><th>What to learn</th><th>Priority</th></tr></thead><tbody>{extras}</tbody></table></div>
<p class="note">The priorities are our judgement. Microsoft gives weights only for the five skill areas.</p>
<div class="box"><h4>Knowing the topics is not enough</h4><ul>
<li>Most questions give a situation with two or three constraints and ask what you would choose.</li>
<li>After each service, practise that area's question bank and note why the second-best option was wrong.</li>
<li>At the end, take Mock Exam #1 and #2 under the 100-minute timer.</li>
</ul></div>
</section>

<section class="plain">
<h2>Which Microsoft agent SDKs to learn</h2>
<p>Learn enough to read Python code and choose the right option. The study guide asks you to use Foundry SDKs and connectors, and expects Python experience.</p>
<div class="tbl"><table><thead><tr><th>SDK or tool</th><th>How much to learn</th><th>What to know</th></tr></thead><tbody>
<tr><td><b>Foundry SDK</b> (<code>azure-ai-projects</code>)</td><td>Learn well</td><td>Connect to a project, create and run an agent, add tools, handle conversations, run evaluations</td></tr>
<tr><td><b>OpenAI SDK with the Responses API</b></td><td>Learn well</td><td>Call a deployed model, function calling, structured output</td></tr>
<tr><td><b>Azure Identity</b> (<code>DefaultAzureCredential</code>)</td><td>Learn well</td><td>Sign in without keys</td></tr>
<tr><td><b>Microsoft Agent Framework</b></td><td>Learn the basics</td><td>Agents, tools, and multi-agent patterns: sequential, concurrent, handoff and group chat</td></tr>
<tr><td><b>Semantic Kernel and AutoGen</b></td><td>Skip</td><td>Agent Framework is their successor</td></tr>
<tr><td><b>Microsoft 365 Agents SDK and Copilot Studio</b></td><td>Skip</td><td>The study guide does not mention them</td></tr>
</tbody></table></div>
<p class="note">The study guide does not name Agent Framework or say which SDKs to skip, so these levels are our judgement.</p>
<p>Recognise the usual flow in code: sign in, connect to the project, create the agent, send a message and read the response.</p>
</section>

<section class="plain">
<h2>Microsoft Foundry: concept checklist</h2>
<p>Azure AI Foundry is now called Microsoft Foundry. The study guide describes skills, and the list below adds the Foundry feature names that fall under them.</p>
{groups}
</section>'''
