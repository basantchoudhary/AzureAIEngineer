"""Plain-language lessons for Domain 1, skills "Set up AI solutions in Foundry" and
"Manage quotas, scaling, rate limits and cost".
Rules for this file: full sentences, every term defined before use, no analogies, no arrow chains in prose.
Every fact was checked against Microsoft Learn in December 2026 (pages listed in each lesson's last line)."""
from d1_plain import node, flow, L  # noqa: F401

DOCS = "https://learn.microsoft.com/azure/foundry/"


def a(path, label):
    return '<a href="' + path + '" target="_blank" rel="noopener">' + label + '</a>'


def html():
    lesson_a = """
<section class="plain" id="ops1">
<div class="eyebrow"><b>Extra lesson A · Setup</b>Plan and manage</div>
<h2>Deployment types, quota, rate limits, 429 errors and cost</h2>
<p><b>The problem.</b> A model deployment is the endpoint your app calls. Before you create one, you must decide where the model may process your data, how you pay for it, and how much traffic it can take. If you decide badly, you either pay too much, break a data rule, or see HTTP 429 errors when traffic rises. This lesson gives you a way to decide, and explains what to do when a 429 appears.</p>

<div class="box"><h4>Words used in this lesson</h4>
<dl class="gloss">
<dt>Deployment type</dt><dd>A setting you choose when you deploy a model. It decides where your prompts and answers may be processed, how you pay, and how steady the speed is.</dd>
<dt>Token</dt><dd>A small piece of text, often a few letters or part of a word. Models read and write tokens, and most billing and limits count them.</dd>
<dt>TPM</dt><dd>Tokens per minute. The most tokens a deployment may process in one minute.</dd>
<dt>RPM</dt><dd>Requests per minute. The most calls a deployment may receive in one minute.</dd>
<dt>Quota</dt><dd>The amount of TPM (or of PTUs) that Azure lets your subscription use. You then share that amount out among your deployments. Quota is a limit set by Azure. It costs nothing to hold.</dd>
<dt>Rate limit</dt><dd>The TPM and RPM that one deployment is allowed to use. The TPM you give a deployment becomes its token limit, and the request limit is set in proportion to it.</dd>
<dt>HTTP 429</dt><dd>The service's way of saying "too many requests, slow down".</dd>
<dt>PTU</dt><dd>Provisioned throughput unit. A fixed amount of model processing capacity that Foundry holds for one deployment, whether or not requests are being sent.</dd>
<dt>Data zone</dt><dd>A Microsoft-defined group of regions: United States, European Union, or Asia Pacific.</dd>
</dl></div>

<div class="box"><h4>Who provides what, and what you set</h4>
<div class="tbl"><table><thead><tr><th>Azure provides</th><th>You choose or set</th></tr></thead><tbody>
<tr><td>The model capacity in its data centres, and the routing of your requests.</td><td>The deployment type, which fixes where processing may happen and how you pay.</td></tr>
<tr><td>The quota system: how much TPM or PTU your subscription may use, and the 429 response when a limit is passed.</td><td>The size of each deployment: how much of your quota you give it. For provisioned types, how many PTUs.</td></tr>
<tr><td>The place to request more quota: Manage, then Quota, in the Foundry portal.</td><td>Whether to ask for more quota, and the retry logic in your app.</td></tr>
<tr><td>Prompt caching, switched on by default for supported models, and the batch discount.</td><td>Prompt layout (stable text first), batch jobs for work that can wait, and the choice of model.</td></tr>
</tbody></table></div>
<p class="note">You write no capacity code. The only code you own is the retry handling and the choice of settings.</p></div>

<h3>Step 1. Choose the deployment type</h3>
<p>Ask the four questions in order. Stop at the first one that applies to your workload.</p>
""" + flow(
        node("1. Must data stay in one geography?", "If yes, use Standard or Regional Provisioned. Both process within the Azure geography you pick.", "check"),
        node("2. Must data stay in the US, EU or Asia Pacific?", "If yes, use Data Zone Standard, or Data Zone Provisioned for steady load.", "check"),
        node("3. Is it a large job that can wait up to 24 hours?", "If yes, use Global Batch or Data Zone Batch.", "check"),
        node("4. Otherwise", "Use Global Standard. Move to a Provisioned type when load is steady and latency must be predictable.", "n5"),
    ) + """
<p class="note">A residency rule always comes first. Only when none applies do you ask about batch and then about steady load.</p>

<div class="tbl"><table><thead><tr><th>Type</th><th>Where processing may happen</th><th>How you pay</th><th>Use it for</th></tr></thead><tbody>
<tr><td><b>Global Standard</b></td><td>Any Azure region</td><td>Per token</td><td>The default. New models arrive here first, and it has the lowest price, the broadest regions and the highest default quota.</td></tr>
<tr><td><b>Data Zone Standard</b></td><td>Inside the chosen data zone</td><td>Per token</td><td>Residency in the US, EU or Asia Pacific, with higher default quota than a geography type.</td></tr>
<tr><td><b>Standard</b></td><td>Inside one Azure geography</td><td>Per token</td><td>Geography rules and low volume. It suits bursty load of low to medium size.</td></tr>
<tr><td><b>Global Provisioned</b></td><td>Any Azure region</td><td>Per PTU per hour</td><td>Steady high volume with predictable latency.</td></tr>
<tr><td><b>Data Zone Provisioned</b></td><td>Inside the chosen data zone</td><td>Per PTU per hour</td><td>Data zone residency and predictable latency together.</td></tr>
<tr><td><b>Regional Provisioned</b></td><td>Inside one Azure geography</td><td>Per PTU per hour</td><td>Strict geography rules and predictable latency.</td></tr>
<tr><td><b>Global Batch</b> and <b>Data Zone Batch</b></td><td>Any region, or inside the data zone</td><td>Per token, 50 percent less than Global Standard</td><td>Large offline jobs. The target is 24 hours, with no real-time service level, and batch has its own enqueued-token quota.</td></tr>
<tr><td><b>Developer</b></td><td>Any Azure region</td><td>Per token</td><td>Testing a fine-tuned model only. The deployment lives 24 hours and has no service level agreement and no residency guarantee.</td></tr>
</tbody></table></div>
<p class="note">Not every model supports every type. Check the model's availability by type and region before you plan. A model that is new arrives on Global types first, then Data Zone types, then geography types.</p>

<h3>Step 2. Understand quota and rate limits</h3>
<p>Quota is the amount Azure lets your subscription use. A deployment's rate limit is the part of that quota you gave it. These are two different numbers, which is why a 429 can happen even when you hold plenty of quota.</p>
<div class="tbl"><table><thead><tr><th>Question</th><th>Answer</th></tr></thead><tbody>
<tr><td>What is quota counted in?</td><td>TPM for pay-per-token types, and PTUs for provisioned types.</td></tr>
<tr><td>What is its scope?</td><td>For many models, per subscription, per region, per model and per deployment type. For models moved to subscription-level management (started after 7 May 2026), all Global Standard deployments of one model and version share one pool across every region, and Data Zone Standard shares one pool per data zone. The Scope column on the Quota page of the Foundry portal shows which applies.</td></tr>
<tr><td>How does TPM become RPM?</td><td>The request limit is set in proportion to the token limit, and the ratio varies by model. For older chat models, one unit of capacity is 1,000 TPM and 6 RPM.</td></tr>
<tr><td>What is PTU quota?</td><td>The most PTUs you may deploy, per subscription, per region and per provisioned type. Global, Data Zone and Regional Provisioned are separate pools. The same PTU quota can be used for any supported model.</td></tr>
<tr><td>Does quota guarantee capacity?</td><td>No. For provisioned types, quota is only a limit. If the region has too little free capacity, the deployment fails, so check capacity before you plan.</td></tr>
<tr><td>How do you get more?</td><td>In the Foundry portal, choose Manage, then Quota, pick Token per minute or Provisioned throughput unit, and select Request quota. This portal experience is in public preview. If you cannot submit there, use the quota request form. You may need the Quota Request Operator role. Free tier subscriptions cannot request increases. Approval is not guaranteed, and requests from customers who use their existing quota come first.</td></tr>
</tbody></table></div>
<p>To see quota you need Cognitive Services Usages Reader at subscription scope, as Domain 1 identity lesson 2 explains.</p>

<h3>Step 3. Handle a 429</h3>
<p>A 429 means a limit was passed. Read the message first, because there are two causes with different fixes.</p>
<div class="tbl"><table><thead><tr><th>Kind of 429</th><th>Typical message</th><th>Fix</th></tr></thead><tbody>
<tr><td>Over your deployment's TPM or RPM</td><td>Requests have been limited, or the rate limit is exceeded</td><td>Wait and retry, spread out the load, lower <span class="k">max_tokens</span>, or give the deployment more TPM, moving quota from another deployment if needed.</td></tr>
<tr><td>The service is short of capacity</td><td>The service is temporarily unable to process your request, or the system is under high demand</td><td>Wait and retry. Requesting more quota does not fix this kind.</td></tr>
</tbody></table></div>
""" + flow(
        node("Read the 429", "Is it your limit or a capacity shortage?"),
        node("Wait", "Honour the Retry-After value. Azure OpenAI responses can also carry retry-after-ms."),
        node("Retry with backoff", "Wait longer after each failure, add a little randomness, and stop after a few tries."),
        node("Fix the cause", "Check TPM and RPM use for the model and type. Raise quota, or move steady load to a Provisioned type.", "n5"),
    ) + """
<div class="box"><h4>Why a 429 can appear below your limit</h4><ul>
<li>The token check uses an estimate. It counts the prompt plus the full <span class="k">max_tokens</span> setting, even when the answer is shorter.</li>
<li>The request limit is judged over short windows of one or ten seconds, not over a whole minute. A 600 RPM deployment can be limited when more than 10 requests arrive in one second.</li>
<li>Quota held by the subscription does not help a deployment that you gave little of it.</li>
<li>When Standard deployments are under heavy demand, the service can lower a deployment's effective limit for a while.</li>
</ul></div>

<h3>Step 4. Provisioned throughput: when to choose it</h3>
<div class="tbl"><table><thead><tr><th></th><th>Standard types</th><th>Provisioned types</th></tr></thead><tbody>
<tr><td><b>Capacity</b></td><td>Shared with other customers</td><td>Held for your deployment, even when idle</td></tr>
<tr><td><b>Billing</b></td><td>Per token</td><td>Per PTU per hour, from creation until deletion, whatever you consume</td></tr>
<tr><td><b>Latency</b></td><td>Best effort, no latency service level</td><td>Lower and steadier, with a latency target per model</td></tr>
<tr><td><b>Best when</b></td><td>Traffic is variable, or you are developing, testing or low volume</td><td>Traffic is predictable, sustained and high volume, and users need steady latency</td></tr>
</tbody></table></div>
<ul>
<li>PTUs can be billed hourly, or discounted with an Azure reservation for one month or one year. A reservation does not guarantee capacity. Create the deployment first to confirm capacity, then buy the reservation.</li>
<li>Do not scale a provisioned deployment up and down with traffic. Capacity might not be there when you scale back up.</li>
<li>Spillover is an optional setting that sends overflow requests from a provisioned deployment to a standard deployment in the same Foundry resource. Spilled requests add standard token charges.</li>
</ul>

<h3>Step 5. Cost levers</h3>
<div class="tbl"><table><thead><tr><th>Lever</th><th>Use it when</th><th>The trade-off</th></tr></thead><tbody>
<tr><td>Choose a smaller or cheaper model, or deploy model router</td><td>Requests differ in difficulty. Model router, in its default Balanced mode or its Cost mode, costs less than always calling a frontier model.</td><td>Router can pick a different model for each request. If every request must use the same model, use a direct deployment.</td></tr>
<tr><td>Prompt caching</td><td>Many requests share a long identical start. It is on by default for supported models. Put stable text first.</td><td>Only an exact prefix match helps. On GPT-5.6 and later models, cache writes can be charged.</td></tr>
<tr><td>Batch</td><td>The job is large and can wait.</td><td>24-hour target. Fine-tuned models are not supported.</td></tr>
<tr><td>Fewer tokens per request</td><td>Instructions or answers are longer than needed.</td><td>An output cap that is too low gives cut-off answers that you still pay for.</td></tr>
<tr><td>Provisioned throughput with a reservation</td><td>Load is steady and high.</td><td>PTUs bill hourly even when idle.</td></tr>
<tr><td>Flex processing (preview)</td><td>Requests can wait and are not interactive.</td><td>No latency or service level, and requests can return 429 with no automatic fallback.</td></tr>
</tbody></table></div>
<p class="note">Priority processing is for consistent low latency, not for savings. Quota caps throughput but is not the recommended tool for controlling cost. For spending limits, use cost controls (preview), which can alert or block at a threshold, and Azure Cost Management budgets, which only alert.</p>

<div class="box"><h4>What the exam asks</h4><ul>
<li>"Data must be processed only in the EU, and latency must stay predictable at peak. Which type?" Data Zone Provisioned in the EU data zone.</li>
<li>"A nightly job scores two million documents, and results are needed by morning. Which type is cheapest?" Global Batch, or Data Zone Batch if residency applies. It costs 50 percent less than Global Standard and uses its own quota.</li>
<li>"The app gets 429 at every peak, and the subscription still has unused quota. What is wrong?" The quota is not assigned to the deployment that gets the traffic, so raise that deployment's TPM. Meanwhile, honour Retry-After and retry with backoff.</li>
<li>"You hold approved PTU quota, but creating the deployment fails. Why?" Quota is a limit, not a reservation. The region lacked free capacity. Try fewer PTUs, another region, or later.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Thinking that Global Standard keeps data in your region. Global types may process in any Azure region.</li>
<li>Thinking that approved quota guarantees capacity, or that a bigger Standard quota makes latency predictable. Only Provisioned types do that.</li>
<li>Switching to an API key, or turning off a guardrail, to cure a 429. A 429 is a rate limit, not an access or safety error.</li>
<li>Retrying at once, in a loop. Failed requests count toward your limit, so this keeps you throttled. If your own loop retries, also turn off the SDK's automatic retries so each attempt does not become several.</li>
<li>Using the Developer type for production. It lasts 24 hours and has no service level agreement.</li>
<li>Buying a reservation before you have created the provisioned deployment.</li>
</ul></div>
<p class="note">Practice: """ + a("practice.html#Q-d1-y1", "d1-y1") + " · " + a("practice.html#Q-d1-o1", "d1-o1") + """ · Microsoft Learn: """ + a(DOCS + "foundry-models/concepts/deployment-types", "Deployment types") + """ · """ + a(DOCS + "foundry-models/quotas-limits", "Quotas and limits") + """ · """ + a(DOCS + "openai/concepts/provisioned-throughput", "Provisioned throughput") + """ · """ + a(DOCS + "concepts/optimize-costs", "Cost optimization") + """ · """ + a(DOCS + "concepts/manage-costs", "Cost and FinOps") + """ · """ + a("https://learn.microsoft.com/microsoft-cloud/dev/dev-proxy/concepts/azure-openai-429-token-rate-limit", "Azure OpenAI 429 explained") + """</p>
</section>
"""

    lesson_b = """
<section class="plain" id="ops2">
<div class="eyebrow"><b>Extra lesson B · Setup</b>Automate</div>
<h2>CI/CD for Foundry projects: azd, Bicep and pipelines</h2>
<p><b>The problem.</b> If people create Foundry resources and deploy agents by hand in the portal, the result differs between development and production, and nobody can say who changed what. Continuous integration and continuous delivery, called CI/CD, fixes that. A pipeline is a script that runs on a server each time code changes. It builds the infrastructure and deploys the agent the same way every time, and it can test the result before anyone is affected.</p>

<div class="box"><h4>Words used in this lesson</h4>
<dl class="gloss">
<dt>Azure Developer CLI (azd)</dt><dd>A command-line tool that provisions Azure resources and deploys an application with a few commands. The command <span class="k">azd provision</span> creates infrastructure, <span class="k">azd deploy</span> deploys the code, and <span class="k">azd up</span> does both.</dd>
<dt>Foundry extensions for azd</dt><dd>Add-ons that give azd the <span class="k">azd ai</span> commands for agents, connections and evaluations. They are not on a pipeline runner by default, so the pipeline installs them.</dd>
<dt>Bicep</dt><dd>A file format that describes Azure resources, such as a Foundry resource and its model deployments. The same file gives the same result each time it is deployed.</dd>
<dt>Federated credential (OIDC)</dt><dd>A trust setting that lets a pipeline sign in to Azure with a short-lived token that GitHub or Azure DevOps issues, so no password or client secret is stored.</dd>
<dt>Quality gate</dt><dd>A check in the pipeline that fails the run when a result is below a threshold, for example when too few test questions pass.</dd>
</dl></div>

<h3>The pipeline, from code to a deployed project</h3>
""" + flow(
        node("Commit", "A change to agent code, infrastructure files or evaluation files is pushed."),
        node("Sign in", "The pipeline signs in to Azure with a federated credential. No secret is stored.", "check"),
        node("Provision", "azd provision creates or updates the Foundry resource, project and model deployments from Bicep or Terraform."),
        node("Deploy", "azd deploy creates a new version of the agent in the project."),
        node("Test", "A smoke test invokes the agent. An evaluation run can fail the pipeline if quality is too low.", "n5"),
    ) + """
<p class="note">The generated pipeline runs on a push to main by default, and its first two steps are the same as running azd up on your own machine.</p>

<div class="box"><h4>Who provides what, and what you set</h4>
<div class="tbl"><table><thead><tr><th>Provided for you</th><th>You write or set</th></tr></thead><tbody>
<tr><td>The command <span class="k">azd pipeline config</span>. It detects GitHub or Azure DevOps, creates a service principal, stores the azd values as repository secrets or variables, and generates the workflow file.</td><td>The infrastructure files (Bicep or Terraform) and the agent code, committed to Git.</td></tr>
<tr><td>Short-lived tokens from GitHub or Azure DevOps through federation.</td><td>The role assignments for the pipeline identity, and the federated credential that trusts your repository.</td></tr>
<tr><td>Built-in evaluators that run in the Foundry project.</td><td>The evaluation dataset, the choice of evaluators, and the pass-rate threshold.</td></tr>
</tbody></table></div></div>

<h3>Choosing the way to deploy</h3>
<div class="tbl"><table><thead><tr><th>Need</th><th>Use</th><th>Notes</th></tr></thead><tbody>
<tr><td>Create the Foundry resource, project and model deployments the same way every time</td><td>Bicep (or Terraform), run by <span class="k">azd provision</span></td><td>A model deployment is the Azure resource type <span class="k">Microsoft.CognitiveServices/accounts/deployments</span>. It takes a model (name, version, format) and a SKU, which carries the deployment type and the capacity.</td></tr>
<tr><td>Deploy a new version of a hosted agent</td><td><span class="k">azd deploy</span></td><td>For code deployment it uploads the source package. For container deployment it builds the image, pushes it to Azure Container Registry and creates the version.</td></tr>
<tr><td>Release only an application change</td><td><span class="k">azd deploy</span> alone</td><td>Skip provisioning when the infrastructure files did not change. Shared infrastructure can stay in the platform team's own pipeline.</td></tr>
<tr><td>Several environments</td><td>One azd environment per stage</td><td>For example, the main branch to production and a develop branch to staging, each with its own azd environment values, so resources stay separate.</td></tr>
</tbody></table></div>

<h3>GitHub Actions or Azure DevOps</h3>
<div class="tbl"><table><thead><tr><th></th><th>GitHub Actions</th><th>Azure DevOps</th></tr></thead><tbody>
<tr><td><b>Generated by</b></td><td><span class="k">azd pipeline config</span> writes <span class="k">.github/workflows/azure-dev.yml</span></td><td><span class="k">azd pipeline config</span> writes <span class="k">azure-pipelines.yml</span></td></tr>
<tr><td><b>Sign-in without a secret</b></td><td>The job needs the permissions <span class="k">id-token: write</span> and <span class="k">contents: read</span>. It runs <span class="k">azd auth login</span> with <span class="k">--federated-credential-provider github</span>. The federated credential uses issuer <span class="k">https://token.actions.githubusercontent.com</span> and audience <span class="k">api://AzureADTokenExchange</span>, and its subject must match the token's actual subject exactly.</td><td>An Azure Resource Manager service connection that uses workload identity federation. Service connections that use the old Azure DevOps issuer are deprecated and retire on 1 July 2027. New ones use the Microsoft Entra issuer by default.</td></tr>
<tr><td><b>Extensions</b></td><td>Add a step: <span class="k">azd ext install microsoft.foundry</span></td><td>The same step. Check that the generated file has equivalent install, sign-in, provision and deploy steps.</td></tr>
</tbody></table></div>
<p>Give the pipeline identity the least access that works. For code deployment of a hosted agent, Learn names Foundry User and Contributor on the target project. For provisioning, you may also need Foundry Owner together with Azure roles. Do not give Contributor at subscription scope when a dedicated resource group is enough.</p>

<h3>Evaluations as a quality gate (preview)</h3>
<p>After deployment, a pipeline should test the agent. There are two ways, and the second one can fail the pipeline.</p>
<div class="tbl"><table><thead><tr><th>Option</th><th>What it does</th><th>Status</th></tr></thead><tbody>
<tr><td><span class="k">azd ai agent eval run</span></td><td>Runs the quick evaluation described in <span class="k">eval.yaml</span>. It does not support quality gates.</td><td>The article carries a preview notice for its preview items.</td></tr>
<tr><td><span class="k">azd ai eval run start --fail-on pass-rate=0.8</span></td><td>Runs a registered evaluation and exits with code 1 when the pass rate is below the threshold. It needs the separate extension <span class="k">azure.ai.evaluations</span> and azd 1.33.0 or later, with the configuration in <span class="k">evals/azure.eval.yaml</span>.</td><td>Preview</td></tr>
<tr><td>The GitHub Action <span class="k">microsoft/ai-agent-evals</span></td><td>Runs offline evaluation of Foundry agents from a dataset of test queries and a list of evaluators, then writes a summary with statistical analysis.</td><td>Preview</td></tr>
</tbody></table></div>
<p class="note">Pass rate means passed test cases divided by total test cases. Failed, errored and skipped rows all count against the run. The command exits with code 1 both for a quality breach and for an operational failure, so read the message to tell them apart. A quality breach prints "evaluation quality gate not met".</p>

<h3>Pipeline settings that matter</h3>
<ul>
<li>Always add <span class="k">--no-prompt</span> to azd commands in a pipeline. Without it, a missing value can wait for input until the job times out.</li>
<li>A direct <span class="k">azd ai</span> command that runs outside an azd project needs to know the Foundry project. Set the environment variable <span class="k">FOUNDRY_PROJECT_ENDPOINT</span>, or run <span class="k">azd ai project set</span> early in the job.</li>
<li>By default a hosted agent's endpoint follows the latest version, so a pipeline that deploys and then tests can change production traffic before the test runs. For a gated release, pin production to its current version before deploying, test the new version, then promote it after approval.</li>
<li>A concurrency group in GitHub Actions serialises that workflow's deployments. It does not lock the agent against other tools.</li>
</ul>

<div class="box"><h4>What the exam asks</h4><ul>
<li>"A pipeline must sign in to Azure without storing a password. What do you configure?" A federated credential (OpenID Connect) on a Microsoft Entra application or managed identity. In GitHub Actions the job also needs the permission <span class="k">id-token: write</span>.</li>
<li>"Which command generates the workflow file and sets up the pipeline identity for GitHub or Azure DevOps?" <span class="k">azd pipeline config</span>.</li>
<li>"A pipeline step fails with an unknown <span class="k">azd ai</span> command on a fresh runner. Why?" The Foundry extensions are not on the runner. Add <span class="k">azd ext install microsoft.foundry</span> before any <span class="k">azd ai</span> or <span class="k">azd up</span> step.</li>
<li>"The release must stop if fewer than 80 percent of test cases pass. What do you use?" The evaluation extension with <span class="k">--fail-on pass-rate=0.8</span> (preview).</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Storing a client secret in the repository when federation is available. The Learn evaluation guide says not to add AZURE_CLIENT_SECRET, because OIDC replaces it.</li>
<li>Letting pull requests from forks request an OIDC token. Run live jobs only for same-repository pull requests, and do not use <span class="k">pull_request_target</span> for them.</li>
<li>Copying owner or repository IDs from another repository into the federated credential. Compare the token's real issuer, audience and subject.</li>
<li>Re-running <span class="k">azd ai agent init</span> on every pipeline run. It is a one-time authoring step.</li>
<li>Treating any non-empty output as a passed smoke test. Check for the expected content in the answer.</li>
<li>Committing Terraform state, saved plans or the .azure folder to Git.</li>
</ul></div>
<p class="note">Practice: """ + a("practice.html#Q-d1-m1", "d1-m1") + """ · Microsoft Learn: """ + a(DOCS + "agents/how-to/set-up-ci-cd-cli", "Set up CI/CD with azd") + """ · """ + a(DOCS + "agents/quickstarts/set-up-cicd-hosted-agent", "Hosted agent CI/CD quickstart") + """ · """ + a(DOCS + "how-to/evaluation-github-action", "Run an evaluation in GitHub Actions (preview)") + """ · """ + a("https://learn.microsoft.com/azure/templates/microsoft.cognitiveservices/2026-11-01/accounts/deployments", "Bicep: accounts/deployments") + """ · """ + a("https://learn.microsoft.com/azure/devops/pipelines/release/configure-workload-identity", "Azure DevOps workload identity service connection") + """</p>
</section>
"""
    return lesson_a + lesson_b
