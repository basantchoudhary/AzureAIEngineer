"""The big picture: one agent request end to end, where guardrails and gateways fit.
Facts checked on Microsoft Learn, 6 Dec 2026 (Foundry overview, Agent Service overview, guardrails overview,
AI gateway in API Management, Azure AI Gateway in Foundry, bring your own model to Agent Service)."""
from d1_plain import node, flow

CSS = """
.bp-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:12px;background:var(--surface);padding:8px}
.bp-wrap svg{min-width:960px;width:100%;height:auto;display:block}
.bp text{font:500 13px var(--sans);fill:var(--ink)}
.bp .t{font:700 14px var(--display)}
.bp .s{font:500 12px var(--sans);fill:var(--muted)}
.bp .i{font-style:italic;fill:var(--muted)}
.bp .box{fill:#fff;stroke:var(--azure);stroke-width:1.6}
.bp .agent{fill:#fff;stroke:var(--accent);stroke-width:2}
.bp .opt{fill:#fff;stroke:var(--muted);stroke-width:1.5;stroke-dasharray:6 4}
.bp .plat{fill:#F1F6FD;stroke:var(--azure);stroke-width:2.5}
.bp .bar{fill:#fff;stroke:var(--line);stroke-width:1.2}
.bp .link{stroke:#9AA6B8;stroke-width:1.5;stroke-dasharray:4 3;fill:none}
.bp .arrow{stroke:var(--muted);stroke-width:1.8;fill:none;marker-end:url(#ah)}
.bp .step{fill:var(--azure)}
.bp .stepn{fill:#fff;font:700 12px var(--sans);text-anchor:middle}
.bp .g{fill:#F2A900;stroke:#8A5A00;stroke-width:1.2}
.bp .gn{fill:#1a1100;font:700 11px var(--sans);text-anchor:middle}
.bp .c{text-anchor:middle}
.bp .m{fill:#6B3FB5;stroke:#3F2478;stroke-width:1.2}
.bp .w{fill:#0D776D;stroke:#08463F;stroke-width:1.2}
.bp .k{fill:#35435B;stroke:#18202E;stroke-width:1.2}
.bp .e{fill:#1F7A3A;stroke:#0F4A22;stroke-width:1.2}
.bp .mn{fill:#fff;font:700 11px var(--sans);text-anchor:middle}

.chain{display:flex;flex-wrap:wrap;gap:8px;align-items:stretch}
.chain .n{flex:1 1 170px;min-width:0;border-radius:10px;padding:10px 12px;font-size:14px;line-height:1.4}
.chain .n b{display:block;margin-bottom:2px}
.chain .n.ms{border:1.6px solid var(--azure);background:#F1F6FD}
.chain .n.you{border:1.6px dashed var(--accent);background:var(--accent-soft)}
.chain .n.ext{border:1.6px dotted var(--muted);background:#fff}
.chain .n.chk{border:1.6px solid #C98A00;background:#FFF7E0}.chain .n.chk .who{color:#8A5A00}
.chain .ar{align-self:center;font:700 20px var(--mono);color:var(--muted)}
.chain .who{display:block;font:600 11px var(--mono);letter-spacing:.06em;text-transform:uppercase;margin-bottom:3px}
.chain .n.ms .who{color:var(--azure)}.chain .n.you .who{color:var(--accent)}.chain .n.ext .who{color:var(--muted)}
.path{border:1px solid var(--line);border-radius:12px;background:var(--surface);padding:14px 16px;display:grid;gap:10px}
.path h3{margin:0}
.path .pw{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px;font-size:14.5px}
.path .pw p{margin:0;max-width:none}
.key{display:flex;flex-wrap:wrap;gap:12px;font-size:14px}
.key span{display:inline-flex;gap:6px;align-items:center}
.key i{display:inline-block;width:26px;height:16px;border-radius:5px}
.key .k1{border:1.6px solid var(--azure);background:#F1F6FD}.key .k2{border:1.6px dashed var(--accent);background:var(--accent-soft)}.key .k4{border:1.6px solid #C98A00;background:#FFF7E0}.key .k3{border:1.6px dotted var(--muted);background:#fff}
.legend{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px}
.legend ol,.legend ul{margin:0;padding-left:20px;display:grid;gap:5px;font-size:14.5px}
.dot{display:inline-block;width:18px;height:18px;border-radius:50%;text-align:center;font:700 11px/18px var(--sans);margin-right:4px;vertical-align:middle}
.dot.b{background:var(--azure);color:#fff}.dot.a{background:#F2A900;color:#1a1100}.dot.m{background:#6B3FB5;color:#fff}.dot.w{background:#0D776D;color:#fff}.dot.k{background:#35435B;color:#fff}.dot.e{background:#1F7A3A;color:#fff}
"""


def n2(kind, who, title, body):
    return f'<div class="n {kind}"><span class="who">{who}</span><b>{title}</b>{body}</div>'


def chain(*nodes):
    out = []
    for i, nd in enumerate(nodes):
        if i:
            out.append('<div class="ar" aria-hidden="true">→</div>')
        out.append(nd)
    return '<div class="chain">' + "".join(out) + '</div>'


def path(title, nodes, pick, watch):
    return (f'<div class="path"><h3>{title}</h3>{chain(*nodes)}'
            f'<div class="pw"><p><b>Pick it when:</b> {pick}</p><p><b>Watch out:</b> {watch}</p></div></div>')


MS, YOU, EXT = "Microsoft runs this", "You run this", "Someone else runs this"


def choices():
    key = '<div class="key"><span><i class="k1"></i>Microsoft runs it for you</span><span><i class="k2"></i>You run it</span><span><i class="k3"></i>Another provider, or a place you pick</span></div>'
    c1 = "".join([
        path("1A · Prompt agent: Foundry runs the agent for you", [
            n2("you", YOU, "Your app", "Calls the agent's endpoint, signed in with Entra ID."),
            n2("ms", MS, "Foundry Agent Service", "Holds the agent (instructions, a model, tools). Runs it, scales it, keeps conversations, versions and traces."),
            n2("ms", MS, "Model and tools", "Called by the agent inside Foundry."),
        ], "You want the fastest start and the agent needs no custom orchestration code. You configure it in the portal, with an SDK, REST or azd.",
           "You can only use instructions and the supported tools. Cost is per model call plus tool use. No container or compute to manage."),
        path("1B · Hosted agent: your code, Foundry runs the machine", [
            n2("you", YOU, "Your app", "Calls the agent's dedicated endpoint."),
            n2("ms", MS, "Endpoint, identity and scaling", "Each hosted agent gets its own endpoint and its own Entra identity. Foundry starts a separate sandbox for each session."),
            n2("you", YOU, "Your agent code in a container", "You write it in Python or C# and push the image to Azure Container Registry. Foundry runs it."),
            n2("ms", MS, "Models, toolbox tools, your Azure services", "Reached with the agent's identity."),
        ], "You need your own framework (such as Microsoft Agent Framework or LangGraph), custom protocols, control of CPU and memory, or state kept between turns.",
           "You maintain the code, packaging and dependencies. You are billed for the CPU and memory you allocate to each active session, plus model and tool use."),
        path("1C · Your own agent code, running elsewhere", [
            n2("you", YOU, "Your agent code on your compute", "For example Azure Container Apps, AKS, App Service, another cloud or on-premises. You run scaling, security and tracing."),
            n2("ms", MS, "Foundry project endpoint", "You call the Responses API directly. No saved agent resource."),
            n2("ms", MS, "Foundry models and tools", "Used by your code."),
        ], "You already have an agent app or framework and only want Foundry's models and tools.",
           "Features that need a saved prompt agent, such as the Copilot harness and prompt-agent optimisation, are not available. You own everything around the call."),
    ])
    c2 = "".join([
        path("2A · Direct to Foundry (no gateway)", [
            n2("you", YOU, "Agent or app", "Signs in with Entra ID or a managed identity."),
            n2("ms", MS, "Foundry project endpoint", "One endpoint for every deployment type, with the same authentication."),
            n2("ms", MS, "Model deployment", "Foundry's guardrail, quota and tracing apply."),
        ], "One team runs one workload and Foundry's own controls are enough.",
           "Nothing shared across teams. Each app manages its own limits and keys."),
        path("2B · Through an AI gateway", [
            n2("you", YOU, "Agent code or app", "Calls the gateway's endpoint instead of the model's."),
            n2("you", YOU, "AI gateway", "Azure AI Gateway or API Management. Applies limits, routing and failover, safety policy and logging."),
            n2("ext", "Foundry or another provider", "Model backend", "A Foundry deployment, another provider, or a model you host."),
        ], "Many apps or teams share models and need separate limits, one endpoint across providers, failover, or central logs.",
           "The gateway only controls traffic that goes through it. A call straight to the backend bypasses it. It is one more service to run and keep available."),
        path("2C · A Foundry prompt agent using a connected model behind a gateway", [
            n2("ms", MS, "Foundry prompt agent", "Model is set as connection-name/model-name."),
            n2("you", YOU, "AI gateway", "Reached through a connection you create in the project."),
            n2("ext", "You or another provider", "Model backend", "Bring your own model."),
        ], "You want Foundry's agent features but must keep the model behind your own gateway.",
           "Works with prompt agents only. Not supported with connected models: Foundry guardrails, Foundry IQ knowledge bases, agent memory, agent optimisation. Some tools, such as Grounding with Bing Search, are also not supported. You are responsible for safety on that model."),
    ])
    c3 = "".join([
        path("3A · Serverless API deployment (the preferred option)", [
            n2("ms", MS, "Microsoft-hosted endpoint", "You never see the servers. You pick a deployment type: Global, Data Zone or Standard, plus Provisioned or Batch."),
            n2("ms", MS, "Foundry Models", "Models sold by Azure, such as Azure OpenAI models and Anthropic, Mistral, Cohere and Meta models."),
        ], "Almost always. It has the most features: the deployment types, built-in guardrails, keyless sign-in and private networking.",
           "You pay per token, or for reserved capacity with provisioned throughput. The type decides where data is processed."),
        path("3B · Managed compute (open-source and custom models)", [
            n2("ms", MS, "Dedicated GPU capacity", "Foundry sizes it, provisions the GPUs and patches the runtime. You own no virtual machines."),
            n2("ms", MS, "Open-source, partner or custom model", "Served on the same project endpoint as other deployments."),
        ], "You need an open-source or custom-weight model that is not offered as serverless.",
           "Billed per hour per GPU while it runs. Quota is counted in GPUs and is separate from Azure VM quota. Processing is Global or Data Zone. Built-in content filtering is not available, so add your own safety checks."),
        path("3C · Foundry Local on Azure Local (preview)", [
            n2("ms", "Microsoft runs this", "Deploy from the Foundry portal", "You pick eligible models and deploy them to your clusters."),
            n2("you", YOU, "Your Azure Local clusters", "Azure Arc-enabled Kubernetes clusters that you own and operate. The model runs here."),
        ], "The model must run on infrastructure you own.",
           "You operate the hardware and pay for it. Data is processed in your environment. It is a preview feature."),
        path("3D · A model hosted somewhere else, reached through a gateway", [
            n2("you", YOU, "Gateway and connection", "Connected into Foundry as a connected model."),
            n2("ext", "You or another provider", "Model endpoint", "Hosted outside Foundry."),
        ], "The model already lives elsewhere and must stay there.",
           "Same limits as 2C. You manage data handling and safety for that model."),
    ])
    recipes = [
        ("R1 · Simplest", "1A Prompt agent", "2A Direct", "3A Serverless", "Start here. Least to run."),
        ("R2 · Custom orchestration", "1B Hosted agent", "2A Direct", "3A Serverless", "Your framework, Foundry runs the compute. Use a Provisioned type for steady heavy traffic."),
        ("R3 · App you already run", "1C Your code elsewhere", "2A Direct", "3A Serverless", "Use Foundry only for models and tools."),
        ("R4 · Shared by many teams", "1A or 1B", "2B Gateway", "3A Serverless and other providers", "Central limits, routing and logs. Apps must call the gateway endpoint."),
        ("R5 · Open-source model", "1A, 1B or 1C", "2A Direct", "3B Managed compute", "No built-in content filtering. Add Content Safety calls in code or at a gateway."),
        ("R6 · Model on your own hardware", "1A or 1C", "2C Connected model", "3C or 3D", "Fewest Foundry features. You own safety and data handling."),
    ]
    rows = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in recipes)
    table = ('<div class="tbl"><table><thead><tr><th>Recipe</th><th>1 · Where the agent runs</th><th>2 · How it reaches the model</th>'
             '<th>3 · Where the model runs</th><th>Why choose it</th></tr></thead><tbody>' + rows + '</tbody></table></div>')
    return f"""<section class="plain" id="choices">
<h2>Three separate choices, and the combinations that make sense</h2>
<p>There is no single way to build and run an agent. There are <b>three separate choices</b>. Each has a few options, and you can combine them. Learn one choice at a time.</p>
<div class="tbl"><table><thead><tr><th>Choice</th><th>The question it answers</th><th>Options</th></tr></thead><tbody>
<tr><td><b>1</b></td><td>Where does the agent's code run, and who runs it?</td><td>1A prompt agent · 1B hosted agent · 1C your own code elsewhere</td></tr>
<tr><td><b>2</b></td><td>How does the agent or app reach the model?</td><td>2A direct · 2B through an AI gateway · 2C a connected model behind a gateway</td></tr>
<tr><td><b>3</b></td><td>Where does the model run, and who runs the machine?</td><td>3A serverless · 3B managed compute · 3C Azure Local · 3D hosted elsewhere</td></tr>
</tbody></table></div>
{key}
<h2 style="font-size:1.35rem">Choice 1: where the agent runs</h2>
{c1}
<p class="note">A voice-based prompt agent works like 1A for real-time speech: Foundry runs the voice orchestration and you connect through Voice Live.</p>
<h2 style="font-size:1.35rem">Choice 2: how the agent or app reaches the model</h2>
{c2}
<h2 style="font-size:1.35rem">Choice 3: where the model runs</h2>
{c3}
<p class="note">You can also skip deployment while experimenting. Instant access (preview) calls supported models by name with no deployment.</p>
<h2 style="font-size:1.35rem">Who runs the machine, in one table</h2>
<div class="tbl"><table><thead><tr><th>Option</th><th>Who runs the servers</th><th>What you manage</th><th>How you pay</th></tr></thead><tbody>
<tr><td>1A Prompt agent</td><td>Microsoft</td><td>The agent's configuration</td><td>Model calls and tool use</td></tr>
<tr><td>1B Hosted agent</td><td>Microsoft runs a sandbox per session</td><td>Your code, container image and dependencies</td><td>Allocated CPU and memory per active session, plus model and tool use</td></tr>
<tr><td>1C Code elsewhere</td><td>You</td><td>Everything around the Foundry call</td><td>Your compute, plus Foundry model use</td></tr>
<tr><td>3A Serverless model</td><td>Microsoft</td><td>The deployment type and quota</td><td>Per token, or reserved capacity</td></tr>
<tr><td>3B Managed compute</td><td>Microsoft, on GPUs dedicated to you</td><td>The model choice and scaling</td><td>Per hour per GPU</td></tr>
<tr><td>3C Azure Local</td><td>You</td><td>The clusters and hardware</td><td>Your own infrastructure costs</td></tr>
</tbody></table></div>
<h2 style="font-size:1.35rem">Combinations that make sense</h2>
{table}
<p class="note">Facts checked on Microsoft Learn on 6 December 2026: <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank" rel="noopener">Agents in Foundry</a>, <a href="https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agents" target="_blank" rel="noopener">Hosted agents</a>, <a href="https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents" target="_blank" rel="noopener">Prompt agents</a>, <a href="https://learn.microsoft.com/azure/foundry/concepts/deployments-overview" target="_blank" rel="noopener">Deployment overview</a>, <a href="https://learn.microsoft.com/azure/foundry/concepts/managed-compute-overview" target="_blank" rel="noopener">Managed compute</a>, <a href="https://learn.microsoft.com/azure/foundry/agents/how-to/ai-gateway" target="_blank" rel="noopener">Bring your own model</a>.</p>
</section>
"""


def svg():
    return '''<div class="bp-wrap"><svg class="bp" viewBox="0 0 1100 690" role="img" aria-label="End-to-end picture of one agent request, with an optional AI gateway on the model and tool calls">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#56627A"/></marker></defs>

<!-- client -->
<rect class="box" x="20" y="260" width="190" height="110" rx="10"/>
<text class="t c" x="115" y="292">User or client app</text>
<text class="c" x="115" y="314">Web, Teams, Copilot,</text>
<text class="c" x="115" y="332">or your own API</text>
<text class="s c" x="115" y="356">Signed in with Entra ID</text>

<!-- Foundry platform -->
<rect class="plat" x="300" y="30" width="780" height="640" rx="14"/>
<text class="t" x="320" y="58">Microsoft Foundry resource (a managed platform)</text>
<text class="s" x="320" y="76">Microsoft runs the servers. You configure what runs on them.</text>

<rect class="box" x="320" y="92" width="740" height="400" rx="12"/>
<text class="t" x="336" y="116">Project: the endpoint your app calls</text>

<!-- agent service -->
<rect class="agent" x="340" y="135" width="230" height="335" rx="10"/>
<text class="t" x="355" y="160">Foundry Agent Service</text>
<text class="s" x="355" y="182">The agent holds:</text>
<text x="355" y="204">• instructions</text>
<text x="355" y="224">• a model to think with</text>
<text x="355" y="244">• tools it may call</text>
<text class="s" x="355" y="276">The service also:</text>
<text x="355" y="298">• keeps the conversation</text>
<text x="355" y="318">• stores memory (preview)</text>
<text x="355" y="338">• scales and traces runs</text>
<text class="s" x="355" y="370">Two ways to build:</text>
<text x="355" y="392">Prompt agent: Foundry</text>
<text x="355" y="410">runs it for you</text>
<text x="355" y="432">Hosted agent: you</text>
<text x="355" y="450">package your own code</text>

<!-- optional AI gateway between the agent and the models and tools -->
<rect class="opt" x="610" y="125" width="150" height="355" rx="10"/>
<text class="t c" x="685" y="152">AI gateway</text>
<text class="s i c" x="685" y="170">optional</text>
<text class="c" x="685" y="262">Limits tokens</text>
<text class="c" x="685" y="282">Routes and fails over</text>
<text class="c" x="685" y="302">Safety policy</text>
<text class="c" x="685" y="322">Logs every call</text>
<text class="s c" x="685" y="446">Azure AI Gateway or</text>
<text class="s c" x="685" y="462">API Management</text>

<!-- model -->
<rect class="box" x="810" y="135" width="240" height="150" rx="10"/>
<text class="t" x="825" y="160">Model deployment</text>
<text x="825" y="184">Hosted by Foundry Models</text>
<text x="825" y="204">Type sets data location</text>
<text x="825" y="222">and how you pay</text>
<text x="825" y="246">Quota limits tokens a minute</text>
<text x="825" y="266">Guardrail: default or yours</text>

<!-- tools -->
<rect class="box" x="810" y="315" width="240" height="150" rx="10"/>
<text class="t" x="825" y="340">Tools and knowledge</text>
<text x="825" y="364">Foundry IQ, AI Search</text>
<text x="825" y="384">Azure Functions, OpenAPI</text>
<text x="825" y="404">MCP servers</text>
<text x="825" y="424">File search, code interpreter</text>
<text class="s" x="825" y="450">Reached with a managed identity</text>

<!-- arrows -->
<line class="arrow" x1="210" y1="300" x2="340" y2="300"/>
<line class="arrow" x1="340" y1="345" x2="210" y2="345"/>
<line class="arrow" x1="570" y1="190" x2="810" y2="190"/>
<line class="arrow" x1="810" y1="228" x2="570" y2="228"/>
<line class="arrow" x1="570" y1="380" x2="810" y2="380"/>
<line class="arrow" x1="810" y1="425" x2="570" y2="425"/>
<line class="arrow" x1="930" y1="465" x2="930" y2="504"/>

<!-- data and bars -->
<rect class="bar" x="320" y="504" width="740" height="34" rx="8"/>
<text x="336" y="526">Your Azure resources the tools read: AI Search, Storage, Cosmos DB, Key Vault</text>
<rect class="bar" x="320" y="548" width="740" height="34" rx="8"/>
<text x="350" y="570">Security: Entra ID roles, managed identity, private endpoints, Azure Policy</text>
<rect class="bar" x="320" y="592" width="740" height="34" rx="8"/>
<text x="350" y="614">Observability: tracing to Application Insights, evaluations, red teaming</text>

<!-- step badges -->
<circle class="step" cx="275" cy="300" r="11"/><text class="stepn" x="275" y="304">1</text>
<circle class="step" cx="340" cy="135" r="11"/><text class="stepn" x="340" y="139">2</text>
<circle class="step" cx="810" cy="135" r="11"/><text class="stepn" x="810" y="139">3</text>
<circle class="step" cx="810" cy="315" r="11"/><text class="stepn" x="810" y="319">4</text>
<circle class="step" cx="275" cy="345" r="11"/><text class="stepn" x="275" y="349">5</text>
<circle class="step" cx="332" cy="609" r="11"/><text class="stepn" x="332" y="613">6</text>

<!-- guardrail badges -->
<circle class="g" cx="328" cy="300" r="11"/><text class="gn" x="328" y="304">G1</text>
<circle class="g" cx="328" cy="345" r="11"/><text class="gn" x="328" y="349">G4</text>
<circle class="g" cx="604" cy="380" r="11"/><text class="gn" x="604" y="384">G2</text>
<circle class="g" cx="604" cy="425" r="11"/><text class="gn" x="604" y="429">G3</text>

<!-- other guardrail places -->
<circle class="w" cx="760" cy="125" r="11"/><text class="mn" x="760" y="129">W</text>
<circle class="k" cx="210" cy="260" r="11"/><text class="mn" x="210" y="264">C</text>
<circle class="k" cx="570" cy="135" r="11"/><text class="mn" x="570" y="139">C</text>
<circle class="m" cx="604" cy="190" r="11"/><text class="mn" x="604" y="194">M1</text>
<circle class="m" cx="604" cy="228" r="11"/><text class="mn" x="604" y="232">M2</text>
<circle class="e" cx="455" cy="470" r="11"/><text class="mn" x="455" y="474">E</text>
</svg></div>'''


# ---------- small SVG helpers, one idea per picture ----------
def _wrap(h, inner, label):
    return ('<div class="bp-wrap"><svg class="bp" viewBox="0 0 980 %d" role="img" aria-label="%s">'
            '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
            '<path d="M0,0 L10,5 L0,10 z" fill="#56627A"/></marker></defs>%s</svg></div>') % (h, label, inner)


def _box(x, y, w, h, cls, title, lines):
    out = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/><text class="t" x="{x+14}" y="{y+26}">{title}</text>'
    for i, ln in enumerate(lines):
        out += f'<text x="{x+14}" y="{y+50+i*20}">{ln}</text>'
    return out


def _arrow(x1, y1, x2, y2):
    return f'<line class="arrow" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'


def _badge(cx, cy, kind, txt):
    fill, tx = {"step": ("step", "stepn"), "g": ("g", "gn"), "m": ("m", "mn")}[kind]
    return f'<circle class="{fill}" cx="{cx}" cy="{cy}" r="12"/><text class="{tx}" x="{cx}" y="{cy+4}">{txt}</text>'


def path_svg(mode):
    inner = ('<rect class="box" x="20" y="115" width="170" height="100" rx="10"/>'
             '<text class="t c" x="105" y="148">User or client app</text>'
             '<text class="c" x="105" y="170">Web, Teams, Copilot,</text><text class="c" x="105" y="188">or your own API</text>'
             '<text class="s c" x="105" y="206">Signed in with Entra ID</text>'
             '<rect class="plat" x="230" y="15" width="730" height="290" rx="14"/>'
             '<text class="t" x="250" y="42">Foundry project (a managed platform)</text>')
    inner += _box(260, 62, 250, 220, "agent", "Foundry Agent Service",
                  ["Loads the agent", "Keeps the conversation", "Decides what to do next", "Calls the model and tools", "Builds the answer"])
    inner += _box(650, 62, 290, 100, "box", "Model deployment", ["Thinks and writes text", "Hosted by Foundry Models"])
    inner += _box(650, 186, 290, 100, "box", "Tools and knowledge", ["Search, functions, MCP servers", "Reads your data"])
    inner += _arrow(190, 150, 260, 150) + _arrow(260, 185, 190, 185)
    inner += _arrow(510, 95, 650, 95) + _arrow(650, 135, 510, 135)
    inner += _arrow(510, 215, 650, 215) + _arrow(650, 258, 510, 258)
    if mode == "steps":
        inner += _badge(225, 150, "step", "1") + _badge(580, 95, "step", "2") + _badge(580, 215, "step", "3") + _badge(225, 185, "step", "4")
    else:
        inner += (_badge(225, 150, "g", "G1") + _badge(225, 185, "g", "G4") + _badge(580, 215, "g", "G2") + _badge(580, 258, "g", "G3")
                  + _badge(580, 95, "m", "M1") + _badge(580, 135, "m", "M2"))
    return _wrap(320, inner, "One agent request through the Foundry Agent Service")


def hub_svg():
    def side(x, y, title, ln):
        return _box(x, y, 270, 76, "box", title, [ln])
    inner = ""
    left = [(30, 20, "Identity and roles", "Entra ID, managed identity, RBAC"),
            (30, 126, "Private networking", "Private endpoints, virtual networks"),
            (30, 232, "Quotas and deployment types", "Limits, data location, cost")]
    right = [(680, 20, "Guardrails", "Safety checks on input, tools, output"),
             (680, 126, "Tracing and monitoring", "Application Insights, dashboards"),
             (680, 232, "Evaluations", "Score quality, red-team before release")]
    for x, y, t, l in left:
        inner += f'<line class="link" x1="300" y1="{y+38}" x2="370" y2="160"/>' + side(x, y, t, l)
    for x, y, t, l in right:
        inner += f'<line class="link" x1="680" y1="{y+38}" x2="610" y2="160"/>' + side(x, y, t, l)
    inner += '<line class="link" x1="490" y1="215" x2="490" y2="250"/>'
    inner += _box(370, 110, 240, 100, "agent", "Foundry Agent Service", ["Runs your agent"])
    inner += _box(370, 250, 240, 76, "bar", "Your data and tools", ["AI Search, Storage, Cosmos DB"])
    return _wrap(345, inner, "What Foundry provides around the agent")


def pictures():
    key = '<div class="key"><span><i class="k1"></i>Microsoft runs it</span><span><i class="k2"></i>You run it</span><span><i class="k3"></i>Another provider</span><span><i class="k4"></i>A safety check</span></div>'
    gw_a = chain(
        n2("you", YOU, "Agent", "A Foundry agent, or agent code you run."),
        n2("you", YOU, "AI gateway", "Limits, routing and failover, safety policy, logs."),
        n2("ext", "Foundry or another provider", "Models and tools", "Model deployments and MCP servers."))
    gw_b = chain(
        n2("you", YOU, "App with no agent", "Calls a model directly."),
        n2("you", YOU, "AI gateway", "The same shared policies."),
        n2("ext", "Foundry or another provider", "Model", "The backend."))
    w = chain(
        n2("you", YOU, "Agent or app", "Sends the prompt."),
        n2("chk", "Safety check W", "AI gateway safety policy", "API Management: the llm-content-safety policy. It checks the prompt, and can check the answer too."),
        n2("ext", "Foundry or another provider", "Model", "Never sees a blocked request. API Management returns a 403 error."))
    e = chain(
        n2("you", YOU, "Hosted agent code", "Runs in its sandbox and opens connections."),
        n2("chk", "Safety check E", "Egress control, in the guardrail", "Decides where the agent may connect."),
        n2("ext", "Outside the sandbox", "Other services and the internet", "Only the places you allow."))
    c = chain(
        n2("you", YOU, "Your app or agent code", "Calls a safety service before it calls the model."),
        n2("ms", MS, "Azure AI Content Safety API", "Scans a prompt and up to five documents for attacks."),
        n2("chk", "Safety check C", "Your code decides", "Block, or continue to the model."),
        n2("ext", "Foundry or another provider", "Model", "Called only if your check passes."))
    return f"""<section class="plain" id="pictures">
<h2>Pictures, one idea at a time</h2>
<p>Each picture below shows <b>one idea</b>. Read them in order.</p>
{key}

<h3>Picture 1: the path of one request</h3>
{path_svg("steps")}
<div class="box"><ol>
<li>The user or app calls the project endpoint, signed in with Microsoft Entra ID. The request does not go through an AI gateway first.</li>
<li>The Agent Service calls the model to decide what to do.</li>
<li>If the agent needs data or an action, it calls a tool. The tool reads your Azure resources.</li>
<li>The agent builds the answer and returns it to the user.</li>
</ol></div>

<h3>Picture 2: what Foundry provides around the agent</h3>
{hub_svg()}
<p class="note">These are separate controls, each with its own settings. A guardrail checks content. Roles decide who may call. Quotas limit use. None of them replaces the others.</p>

<h3>Picture 3: where an AI gateway sits (it is optional)</h3>
{gw_a}
<p class="note">With an agent, the gateway sits between the agent and the models and tools it calls.</p>
{gw_b}
<p class="note">With no agent, the gateway sits between the app and the model. In both cases the user's request does not pass through the gateway to reach the agent.</p>

<h3>Picture 4: where Foundry's own guardrail checks</h3>
{path_svg("guard")}
<div class="legend">
<div class="box"><h4>The guardrail on the agent</h4><ul>
<li><span class="dot a">G1</span><b>User input.</b> The prompt coming in.</li>
<li><span class="dot a">G2</span><b>Tool call (preview).</b> What the agent is about to send to a tool.</li>
<li><span class="dot a">G3</span><b>Tool response (preview).</b> What the tool sends back.</li>
<li><span class="dot a">G4</span><b>Output.</b> The final answer.</li>
</ul></div>
<div class="box"><h4>The guardrail on the model deployment</h4><ul>
<li><span class="dot m">M1</span><b>Input.</b> What goes into the model.</li>
<li><span class="dot m">M2</span><b>Output.</b> What comes out.</li>
</ul>
<p class="note">When an agent has its own guardrail, it replaces the model deployment's for that agent's traffic. G2 and G3 work only for tools that support moderation.</p></div>
</div>

<h3>Pictures 5, 6 and 7: other places a safety check can sit</h3>
<p><b>Picture 5. W: a safety policy in the AI gateway.</b></p>
{w}
<p><b>Picture 6. E: network egress control on a hosted agent.</b></p>
{e}
<p><b>Picture 7. C: a check in your own code.</b></p>
{c}
<p class="note">All of these can be used together. The table below says how to set up each one.</p>
</section>
"""


def body():
    legend = '''<div class="legend">
<div class="box"><h4>What happens, in order</h4><ol>
<li>The user or app sends a request to the <b>project endpoint</b>, signed in with Microsoft Entra ID. It does not pass through an AI gateway first.</li>
<li>The <b>Agent Service</b> loads the agent and its conversation.</li>
<li>The agent calls the <b>model deployment</b> to decide what to do. If you use a gateway, this call goes through it.</li>
<li>If the agent needs data or an action, it calls a <b>tool</b>, again through the gateway if you use one. The tool reads your Azure resources.</li>
<li>The final answer goes back to the user.</li>
<li>Every step is recorded as a trace, and evaluations can score a sample of runs.</li>
</ol></div>
<div class="box"><h4>Every place a safety check can sit</h4><ul>
<li><span class="dot a">G</span><b>G1 to G4: Foundry guardrail on the agent.</b> Checks user input, tool call, tool response and output.</li>
<li><span class="dot m">M</span><b>M1, M2: Foundry guardrail on the model deployment.</b> Checks what goes into the model and what comes out.</li>
<li><span class="dot w">W</span><b>W: gateway safety policy.</b> Runs on calls to the model, before they reach it.</li>
<li><span class="dot e">E</span><b>E: network egress control.</b> Limits where a hosted agent may connect.</li>
<li><span class="dot k">C</span><b>C: your own code.</b> In your app, or in a hosted agent.</li>
</ul>
<p class="note">G2 and G3 exist only for agents, and only for tools that support moderation. When an agent has its own guardrail, it replaces the model deployment's for that agent's traffic.</p></div>
</div>'''

    direct = flow(
        node("App", "Calls the project endpoint with an Entra token."),
        node("Foundry project and Agent Service", "Runs the agent. Foundry's own guardrail, quotas, roles and tracing apply.", "check"),
        node("Model deployment and tools", "Called by the agent inside Foundry."),
    )
    governed = flow(
        node("Apps and agents", "Many callers sharing the same models and tools."),
        node("AI gateway", "Sits in front of the models and tools. Shared policies: limits, routing, safety, logging.", "check"),
        node("Models and tools", "Foundry deployments, other providers, MCP servers."),
    )

    return f'''<div class="eyebrow"><b>Big picture</b>One agent request, end to end</div>
<h1>The <span>big picture</span></h1>
<p class="lede">What Foundry is, where a guardrail sits, and where an AI gateway fits. <em>Read the picture first, then the answers below it.</em></p>

<section class="plain">
<h2>Quick answers</h2>
<div class="tbl"><table><thead><tr><th>Your question</th><th>Short answer</th></tr></thead><tbody>
<tr><td><b>What is a Foundry guardrail?</b></td><td>A named group of safety checks that Foundry runs on a model or an agent. Each check says what risk to look for, where to look, and what to do when it is found. Azure provides the detectors. You choose and assign them.</td></tr>
<tr><td><b>Is Foundry a gateway, or a platform that hosts models?</b></td><td>A platform. Foundry hosts model deployments, runs agents, and includes built-in controls. It is not primarily a gateway. It can also connect to a gateway.</td></tr>
<tr><td><b>Do you always go through an AI gateway?</b></td><td><b>No.</b> Microsoft says Foundry's own controls are enough for many single-team workloads, and a gateway adds something to run and depend on. Add one when many apps, teams or providers need shared control.</td></tr>
<tr><td><b>Is there one way to build and run agents?</b></td><td>No. There are three separate choices: where the agent runs, how it reaches the model, and where the model runs. Each has a few options and they combine. See the section below.</td></tr>
<tr><td><b>Where can guardrails sit?</b></td><td>Five places: on the agent (four checkpoints), on the model deployment, in an AI gateway, as network egress controls on hosted agents, and in your own code. They can all be used together.</td></tr>
<tr><td><b>Which gateways exist in Azure?</b></td><td>Azure AI Gateway (a newer, separate resource type) and Azure API Management with its AI gateway features. Foundry can also connect to a supported non-Azure gateway.</td></tr>
</tbody></table></div>
</section>

{pictures()}

{choices()}


<section class="plain">
<h2>Where each guardrail sits, and how you set it up</h2>
<div class="tbl"><table><thead><tr><th>Marker</th><th>Where it sits</th><th>What it checks</th><th>How you set it up</th><th>Can it block?</th></tr></thead><tbody>
<tr><td><span class="dot a">G1</span></td><td>Agent guardrail, <b>user input</b></td><td>The prompt reaching the agent</td><td>Foundry portal: Build, then Guardrails, then Create guardrail. Add controls, then assign it to the agent. Or use guided set-up (preview), which asks questions about the agent. Or the REST API, where a guardrail is called an RAI policy.</td><td>Yes. Agents support annotate and block.</td></tr>
<tr><td><span class="dot a">G2</span></td><td>Same guardrail, <b>tool call</b> (preview)</td><td>The action and data the agent is about to send to a tool</td><td>Pick Tool call as the intervention point in the same guardrail. Works only for tools that support moderation.</td><td>Yes</td></tr>
<tr><td><span class="dot a">G3</span></td><td>Same guardrail, <b>tool response</b> (preview)</td><td>What the tool returns, for example a hidden instruction inside a document</td><td>Pick Tool response as the intervention point. Same tool limits as G2.</td><td>Yes</td></tr>
<tr><td><span class="dot a">G4</span></td><td>Same guardrail, <b>output</b></td><td>The final answer</td><td>Pick Output as the intervention point.</td><td>Yes</td></tr>
<tr><td><span class="dot m">M1 M2</span></td><td>Guardrail on the <b>model deployment</b>, input and output</td><td>Prompts sent to the model and the answers it returns</td><td>Assign a guardrail to the deployment in the portal, or set <span class="k">raiPolicyName</span> on the deployment through the REST API. The default, Microsoft.DefaultV2, is already assigned until you change it.</td><td>Yes. Annotate, or annotate and block. Blocked input returns an error. Blocked output can return a filtered answer.</td></tr>
<tr><td><span class="dot w">W</span></td><td><b>AI gateway</b> safety policy, on the model call</td><td>Prompts going to the model, and optionally the answers</td><td>API Management: add the <span class="k">llm-content-safety</span> policy in the policy XML, with category thresholds, blocklists and prompt-attack checks. Azure AI Gateway: add a policy in its own portal.</td><td>Yes. API Management returns a 403 error.</td></tr>
<tr><td><span class="dot e">E</span></td><td><b>Network egress controls</b> on hosted agents</td><td>The outbound connections the agent makes</td><td>Configured in the same guardrail (RAI policy). Most egress controls are generally available. Transform rules are still preview.</td><td>Limits where the agent can connect</td></tr>
<tr><td><span class="dot k">C</span></td><td><b>Your own code</b></td><td>Anything you write: business rules, or calls to the Azure AI Content Safety API, which can scan a prompt and up to five documents for attacks</td><td>You write it, host it, and keep it updated.</td><td>Only if you code it to</td></tr>
</tbody></table></div>
<div class="box"><h4>How the layers combine</h4><ul>
<li>They stack. A request can pass the gateway policy, the agent's guardrail, the model's guardrail and your code.</li>
<li>For one agent, the agent's own guardrail <b>fully replaces</b> the model deployment's. If the agent has none, it inherits the model's.</li>
<li>A guardrail has three settings you choose: which <b>risks</b> to look for, <b>where</b> to look, and the <b>action</b>. For harm categories you also choose how strict to be. The default blocks medium and high severity.</li>
<li>If the model is reached through a gateway as a connected model, Foundry guardrails are not supported for it, so use W or C.</li>
</ul></div>
</section>

<section class="plain">
<h2>What a Foundry guardrail is</h2>
<p>A <b>guardrail</b> is a named collection of <b>controls</b>. A control defines three things: the risk to detect, the <b>intervention points</b> where to look for it, and the action to take. Foundry assigns one to every model deployment by default (<span class="k">Microsoft.DefaultV2</span>), and you can create your own and assign it to a model or an agent.</p>
<div class="tbl"><table><thead><tr><th>Part</th><th>Example</th></tr></thead><tbody>
<tr><td>Risk</td><td>Hate, violence, sexual content, self-harm, protected material, prompt attacks</td></tr>
<tr><td>Where to look</td><td>User input, tool call, tool response, output</td></tr>
<tr><td>Action</td><td>Annotate (label it), or annotate and block</td></tr>
</tbody></table></div>
<p>The detectors are classification models from Azure AI Content Safety. You write no detector code. A guardrail does <b>not</b> replace roles, quotas or network rules. It only checks content.</p>
</section>

<section class="plain">
<h2>Is Foundry a gateway or a platform?</h2>
<p>Foundry is a <b>managed platform</b>. It hosts the models you deploy, runs the Agent Service, and gives you one place for roles, networking, tracing, evaluations and guardrails. A gateway is a different thing: a control point that sits <b>in front of</b> models and tools and applies shared rules to many callers.</p>
<div class="tbl"><table><thead><tr><th></th><th>Foundry</th><th>An AI gateway</th></tr></thead><tbody>
<tr><td><b>Hosts models</b></td><td>Yes. Model deployments run in Foundry.</td><td>No. It forwards calls to models hosted elsewhere, including Foundry.</td></tr>
<tr><td><b>Runs agents</b></td><td>Yes, through Agent Service.</td><td>No. It does not run your agent.</td></tr>
<tr><td><b>Built-in controls</b></td><td>Roles, quotas, guardrails, tracing, evaluations, cost visibility</td><td>Token limits per team, routing and failover, shared safety policy, logging across many apps</td></tr>
<tr><td><b>Scope</b></td><td>One Foundry resource and its projects</td><td>Many apps, teams, models and providers</td></tr>
<tr><td><b>Required?</b></td><td>It is the platform you build on.</td><td>No. It is optional.</td></tr>
</tbody></table></div>
</section>

<section class="plain">
<h2>Do you always go through a gateway?</h2>
{direct}
<p class="note">Path A: no gateway. The app calls Foundry directly.</p>
{governed}
<p class="note">Path B: apps and agents call models and tools through a gateway. A gateway enforces its policies only for traffic that goes through its endpoint. A call straight to the backend model bypasses it.</p>
<div class="tbl"><table><thead><tr><th>Add a gateway when…</th><th>You can skip it when…</th></tr></thead><tbody>
<tr><td>Several apps or teams share models and need separate limits and keys</td><td>One team runs one workload</td></tr>
<tr><td>You use models from several providers or subscriptions and want one endpoint</td><td>Foundry's guardrails, quotas and tracing meet your needs</td></tr>
<tr><td>Tools and MCP servers must be governed in one place</td><td>You do not want one more service to run and keep available</td></tr>
<tr><td>You need failover and load balancing across model backends</td><td>Global Standard deployments already give you capacity</td></tr>
</tbody></table></div>
</section>

<section class="plain">
<h2>The AI gateways in Azure</h2>
<div class="tbl"><table><thead><tr><th>Option</th><th>What it is</th><th>Use it for</th></tr></thead><tbody>
<tr><td><b>Azure AI Gateway</b></td><td>A newer resource type with its own portal and CLI (<span class="k">az aigateway</span>). It publishes approved models under stable names (aliases) and routes tools through MCP endpoints. Integration inside the Foundry portal is rolling out gradually.</td><td>A platform team giving apps and agents governed access to models and tools. Microsoft calls it the main path for its latest AI gateway features.</td></tr>
<tr><td><b>Azure API Management (AI gateway features)</b></td><td>The long-standing API management service, with AI policies: token limits and metrics, response caching, load balancing and circuit breakers, a content safety policy, and MCP and agent-to-agent APIs.</td><td>Teams that already use API Management, or need full API management with AI endpoints. Existing setups keep working.</td></tr>
<tr><td><b>A non-Azure or self-hosted gateway</b></td><td>A supported gateway you connect to Foundry as a connected model (bring your own model).</td><td>Models you keep behind your own infrastructure.</td></tr>
</tbody></table></div>
<p class="note">Microsoft describes Azure AI Gateway and API Management as complementary. You can use both. They are not the same resource.</p>
<div class="box"><h4>Not a gateway</h4><ul>
<li><b>Model router</b> picks which model answers each prompt inside Foundry. It does not apply organisation-wide policy to many callers.</li>
<li><b>A Foundry guardrail</b> checks content. It does not manage who may call or how much.</li>
</ul></div>
</section>

<section class="plain">
<h2>An important catch: models behind a gateway</h2>
<p>An agent can use a <b>connected model</b>: a model reached through a gateway instead of a deployment inside Foundry. Microsoft's limitations list for connected models says several Foundry features are <b>not supported</b> with them, including <b>Foundry guardrails</b>, Foundry IQ knowledge bases, agent memory and agent optimisation. Some tools, such as Grounding with Bing Search, are also not supported.</p>
<div class="box trapbox"><h4>What this means</h4><ul>
<li>If an agent's model sits behind a gateway, you cannot rely on Foundry guardrails for it. Apply safety at the gateway or in your own code.</li>
<li>For a model deployed inside Foundry, the Foundry guardrail applies as described above.</li>
</ul></div>
</section>

<section class="plain">
<h2>What this means for AI-103</h2>
<ul>
<li>The exam tests the <b>Foundry side</b>: resources and projects, deployment types, Agent Service, guardrails, evaluation, roles and networking.</li>
<li>Gateways are background knowledge. Your services map marks API Management as not tested, but you should be able to say what a gateway is for and that it is optional.</li>
<li>If a question says the agent's model is behind a gateway, remember that Foundry guardrails do not apply to it.</li>
</ul>
</section>

<section class="plain sources">
<p class="note">Sources, checked 6 Dec 2026: <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank" rel="noopener">What is Microsoft Foundry</a> · <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank" rel="noopener">Agents in Foundry</a> · <a href="https://learn.microsoft.com/azure/foundry/guardrails/guardrails-overview" target="_blank" rel="noopener">Guardrails overview</a> · <a href="https://learn.microsoft.com/azure/foundry/configuration/enable-ai-api-management-gateway-portal" target="_blank" rel="noopener">Configure Azure AI Gateway in Foundry</a> · <a href="https://learn.microsoft.com/azure/ai-gateway/compare-api-management-service" target="_blank" rel="noopener">AI Gateway and API Management</a> · <a href="https://learn.microsoft.com/azure/api-management/genai-gateway-capabilities" target="_blank" rel="noopener">AI gateway in API Management</a> · <a href="https://learn.microsoft.com/azure/foundry/agents/how-to/ai-gateway" target="_blank" rel="noopener">Bring your own model to Agent Service</a></p>
</section>'''
