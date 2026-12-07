"""Every line of the official AI-103 study guide (skills measured as of 16 April 2026), with what to study for it.
The first field of each row is Microsoft's wording; the second is our reading of what to learn."""

from exam_audit import AUDIT

SRC = "https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103"

AREAS = [
("D1", "Plan and manage an Azure AI solution", "25–30%", [
 ("Choose the appropriate Foundry services for generative AI and agents", [
  ("Choose an appropriate model for each task, including large language models (LLMs), small language models, multimodal models, and Foundry Tools", "Model catalog, benchmarks, large against small, multimodal, when a Foundry Tool beats a model"),
  ("Choose the appropriate Foundry services for generative tasks, grounding, vector search, agent workflows, or multimodal processing", "Foundry Models, Agent Service, AI Search, Content Understanding: which does which job"),
  ("Choose an appropriate method for retrieval and indexing", "Keyword, vector, hybrid and semantic search, file search tool, Foundry IQ, indexers against pushing documents"),
  ("Choose appropriate memory, tool, and knowledge integration services for agent solutions", "Conversation state and memory, built-in tools, function calling, OpenAPI, MCP, knowledge bases")]),
 ("Set up AI solutions in Foundry", [
  ("Design Azure infrastructure for AI apps and agent-based solutions", "Foundry resource and projects, Storage, Search, Cosmos DB, Key Vault, basic and standard agent setup"),
  ("Choose appropriate deployment options", "Global, Data Zone, Regional, Provisioned, Batch, Developer"),
  ("Configure model and agent deployments", "Deployment settings, versions and upgrade policy, rate limits, publishing agents"),
  ("Integrate Foundry projects with continuous integration and continuous deployment (CI/CD) pipelines", "GitHub Actions or Azure DevOps, Bicep, evaluations as a release gate, workload identity")]),
 ("Manage, monitor, and secure AI systems", [
  ("Manage quotas, scaling, rate limits, and cost footprints for model and agent workloads", "TPM and RPM, error 429 and retries, provisioned capacity, cost analysis"),
  ("Monitor model performance, drift, safety events, and grounding quality", "Continuous evaluation, Application Insights, Azure Monitor alerts, groundedness"),
  ("Monitor data ingestion quality, search index health, and relevance performance", "Indexer status and errors, index size, relevance measures"),
  ("Configure security, including managed identity, private networking, keyless credentials, and role policies", "Managed identity, DefaultAzureCredential, private endpoints, Foundry roles")]),
 ("Implement responsible AI across generative AI and agentic systems", [
  ("Configure safety filters, guardrails, risk detection, and content moderation", "Guardrails, severity levels, Prompt Shields, blocklists, Content Safety"),
  ("Apply responsible AI instrumentation, including evaluators, safety evaluations, and explanation tooling", "Quality and safety evaluators, red teaming, tools that explain why a result happened"),
  ("Implement auditing through trace logging, provenance metadata, and approval workflows", "Tracing, citations and content credentials, human approval steps"),
  ("Govern agent behavior with oversight modes, constraints, and tool-access controls", "Autonomy levels, approval for tool calls, allowed tools, tool permissions")])]),
("D2", "Implement generative AI and agentic solutions", "30–35%", [
 ("Build generative applications by using Foundry", [
  ("Deploy and consume LLMs, small models, code models, and multimodal models", "Deploying a model and calling it with the Responses API or Chat Completions"),
  ("Implement retrieval-augmented generation (RAG) in an application", "Chunking, embeddings, retrieval, grounded prompt, citations"),
  ("Design workflows, tool-augmented flows, and multistep reasoning pipelines", "Workflows, tool calls, chaining and branching steps"),
  ("Evaluate models and apps, including detecting fabrications, relevance, quality, and safety", "Evaluators, test datasets, what inputs each evaluator needs"),
  ("Integrate generative workflows into applications by using Foundry SDKs and connectors", "azure-ai-projects, project connections"),
  ("Configure an application to connect to a Foundry project", "Project endpoint, DefaultAzureCredential, role needed")]),
 ("Build agents by using Foundry", [
  ("Define agent roles, goals, conversation-tracking approach, and tool schemas", "Instructions, conversations, JSON schema for tools"),
  ("Build agents that integrate retrieval, function-calling, and conversation memory", "File search or AI Search tool, function calling loop, memory"),
  ("Integrate agent tools, including APIs, knowledge stores, search, content understanding, and custom functions", "OpenAPI, MCP, Azure Functions, tool authentication"),
  ("Implement orchestrated multi-agent solutions", "Sequential, concurrent, handoff, group chat, A2A, Agent Framework"),
  ("Build autonomous or semiautonomous workflows with safeguards and approval flow controls", "Approval steps, limits, stop conditions"),
  ("Integrate monitoring into deployed agents, evaluate agent behavior, and perform error analysis", "Tracing, agent evaluators, reading traces to find the failing step")]),
 ("Optimize and operationalize generative AI systems", [
  ("Tune generation behavior, such as prompt engineering and adjusting model parameters", "System messages, few-shot, temperature, top_p, max tokens, reasoning effort"),
  ("Implement model reflection, chain-of-thought evaluations, and self-critique loops", "Draft, critique and revise loops, when the extra cost is worth it"),
  ("Set up observability by implementing tracing, token analytics, safety signals, and latency breakdowns", "OpenTelemetry, Application Insights, tokens and latency per step"),
  ("Orchestrate multiple models, flows, or hybrid LLM and rules engines", "Model router, routing by task, fixed rules before or after the model")])]),
("D3", "Implement computer vision solutions", "10–15%", [
 ("Design and implement image- and video-generation solutions", [
  ("Implement a solution that generates images from text prompts and reference media", "Image generation models, reference images"),
  ("Implement a solution that generates videos from text prompts and reference media", "Video generation models, asynchronous jobs"),
  ("Configure image-editing workflows, including inpainting, mask‑based edits, and prompt‑driven modifications", "Masks, inpainting, edit calls"),
  ("Implement workflows to edit generated videos", "Remixing or editing a generated video"),
  ("Select and apply appropriate generation and editing controls provided by the platform", "Size, quality, duration, format and similar settings")]),
 ("Design and implement multimodal understanding workflows", [
  ("Build a solution that analyzes visual context by using multimodal models", "Sending images to a multimodal model"),
  ("Configure apps to produce concise or detailed captions for single or multiple images", "Caption prompts, several images in one request, detail setting"),
  ("Implement a solution that enables question‑answering grounded in visual evidence", "Answering only from what is visible"),
  ("Configure generation of alt‑text and extended image descriptions aligned to accessibility guidelines", "Short alt text against long description"),
  ("Implement visual understanding by configuring Azure Content Understanding in Foundry Tools to extract visual characteristics", "Image analyzers and field schemas"),
  ("Implement video analysis workflows to process and interpret video segments", "Video analyzers, segments, transcripts, Video Indexer"),
  ("Configure single‑task and pro‑mode Content Understanding pipelines", "When pro mode is needed"),
  ("Implement solutions that identify objects, components, or regions within images or video", "Object and region detection, bounding boxes, Azure AI Vision against a multimodal model")]),
 ("Implement responsible AI for multimodal content", [
  ("Implement filters to classify unsafe or disallowed visual content", "Image moderation, severity levels"),
  ("Detect and mitigate indirect prompt injection by using embedded text in images", "Prompt Shields, treating text in images as data and not instructions"),
  ("Enforce visual policy rules, such as applying watermarks, flagging prohibited symbols, upholding brand usage requirements, and detecting potentially inappropriate content", "Watermarks and content credentials, custom categories, brand checks")])]),
("D4", "Implement text analysis solutions", "10–15%", [
 ("Apply language model text analysis", [
  ("Implement solutions to extract entities, topics, summaries, and structured JSON outputs by using generative prompting and Foundry Tools", "Structured outputs, Azure Language against a prompt"),
  ("Configure detection of sentiment, tone, safety issues, and sensitive content", "Sentiment, PII detection, Content Safety"),
  ("Build solutions that translate text by using Azure Translator in Foundry Tools or LLM‑powered translation flows", "Translator features, glossaries, custom translation, when to use a model"),
  ("Customize language model outputs for domain tasks, such as compliance summarization and domain extraction", "Prompting, examples, grounding, fine-tuning")]),
 ("Implement speech solutions", [
  ("Implement workflows to convert speech to text and text to speech for agentic interactions", "Real-time, fast and batch transcription, voices, SSML"),
  ("Integrate speech as an agent modality, including custom speech models", "Voice Live, custom speech, phrase lists"),
  ("Enable multimodal reasoning from audio inputs", "Audio-capable models"),
  ("Translate speech into other languages by using language models and Foundry Tools", "Speech translation")])]),
("D5", "Implement information extraction solutions", "10–15%", [
 ("Build retrieval and grounding pipelines", [
  ("Ingest and index content, such as documents, images, audio, and video", "Data sources, indexers, converting media to text first"),
  ("Configure semantic search, hybrid search, and vector search for grounding", "Index fields, vector profiles, semantic configuration"),
  ("Implement enrichment by using custom or built-in skills for text, images, and layout", "Skillsets, custom web API skill, layout skill"),
  ("Configure RAG ingestion flow, including documents and using optical character recognition (OCR)", "Cracking documents, OCR, chunking, embedding"),
  ("Connect retrieval pipelines directly to workflows and agent tools", "AI Search tool and knowledge bases for agents")]),
 ("Extract content from documents", [
  ("Extract information by using multimodal pipelines that combine OCR, layout analysis, and field extraction", "Content Understanding and Document Intelligence"),
  ("Produce clean, grounded representations to use with agents and RAG by using Content Understanding", "Markdown output, source grounding, confidence"),
  ("Implement analyzers for generating structured or markdown outputs for downstream reasoning by using Content Understanding", "Custom analyzers and field schemas")])]),
]

COUNT = sum(len(lines) for *_, skills in AREAS for _, lines in skills)


ORDER = ["Foundry", "AI Search", "Content Understanding", "Speech", "Content Safety", "Language", "Translator", "Entra ID", "CI/CD tools"]


def status(n):
    _, _, taught, q, _ = AUDIT[n]
    if taught == "yes":
        return "Ready" if q else "No questions"
    return "Thin" if taught == "partial" else "Missing"


def count(st):
    return sum(status(n) == st for n in AUDIT)


def body():
    summary = "".join(f"<tr><td><b>{st}</b></td><td>{mean}</td><td>{count(st)}</td></tr>" for st, mean in [
        ("Ready", "Taught and has at least one practice question"), ("No questions", "Taught, but nothing to practise"),
        ("Thin", "Only partly taught"), ("Missing", "Not taught")])
    by_service = ""
    for sv in ORDER:
        mine = [n for n in AUDIT if AUDIT[n][0][0] == sv]
        also = [n for n in AUDIT if sv in AUDIT[n][0][1:]]
        if not mine:
            continue
        rows = "".join(f'<tr><td><a href="#line-{n}">{n}</a></td><td>{AUDIT[n][1]}</td><td>{status(n)}</td></tr>' for n in mine)
        extra = f'<p class="note">Also used in lines {", ".join(map(str, also))}.</p>' if also else ""
        by_service += f'<h3>{sv} ({len(mine)} topics)</h3><div class="tbl"><table><thead><tr><th>Line</th><th>Topic</th><th>Status</th></tr></thead><tbody>{rows}</tbody></table></div>{extra}'
    out, n = "", 0
    for code, area, weight, skills in AREAS:
        out += f'<section class="plain"><h2>{code}. {area} ({weight})</h2>'
        for skill, lines in skills:
            rows = ""
            for line, study in lines:
                n += 1
                services, _, _, q, miss = AUDIT[n]
                gap = f"<br>Missing: {miss}" if miss else ""
                link = '<br><a href="../D2-GenAI-Agents/index.html#line-17">Open the lesson</a>' if n == 17 else ""
                rows += f'<tr id="line-{n}"><td>{n}</td><td>{line}{link}</td><td><b>{", ".join(services)}</b><br>{study}</td><td><b>{status(n)}</b><br>{q} questions{gap}</td></tr>'
            out += f'<h3>{skill}</h3><div class="tbl"><table><thead><tr><th>#</th><th>Exam guide line</th><th>Service and what to study</th><th>On this site</th></tr></thead><tbody>{rows}</tbody></table></div>'
        out += "</section>"
    return f'''<div class="eyebrow"><b>Checklist</b>Exam guide, line by line</div>
<h1>All {COUNT} lines of the <span>exam guide</span></h1>
<p class="lede">Which service, which topic, and whether this site covers it yet. <em>Study by service below, or line by line further down.</em></p>
<p class="note">The line wording is from the <a href="{SRC}" target="_blank" rel="noopener">official AI-103 study guide</a> (skills measured as of 16 April 2026). Service names, topics and "what to study" are our reading of each line. Microsoft says the lines illustrate how a skill is assessed and that related topics may also appear.</p>
<section class="plain"><h2>How ready the site is</h2>
<div class="tbl"><table><thead><tr><th>Status</th><th>Meaning</th><th>Lines</th></tr></thead><tbody>{summary}</tbody></table></div>
<p class="note">Checked on 7 December 2026 against the lessons and practice questions. This is a judgement of the study material, not of what you know.</p></section>
<section class="plain"><h2>By service, then topic</h2>
<p>Each line is listed under its main service.</p>{by_service}</section>
{out}'''
