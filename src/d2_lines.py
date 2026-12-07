"""Domain 2 lessons that follow the exam guide line by line.
Facts checked against Microsoft Learn on 7 December 2026. Code is written from Learn samples and has not been run."""
import html as h

L = "https://learn.microsoft.com/azure/foundry/"


def table(head, rows):
    th = "".join(f"<th>{c}</th>" for c in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def code(s):
    return f'<pre class="code">{h.escape(s)}</pre>'


def line17():
    return f'''<section class="plain" id="line-17">
<div class="eyebrow"><b>Exam guide line 17</b>Service: Microsoft Foundry</div>
<h2>Deploy and call large, small, code and multimodal models</h2>
<p>A <b>deployment</b> is a named copy of a model that you create in Foundry. Your code never calls a model directly. It calls a deployment, by the deployment's name.</p>

<h3>1. Which kind of model</h3>
{table(["Kind", "Choose it when", "Watch out for"], [
  ["<b>Large language model</b>", "The task needs hard reasoning or broad knowledge", "Higher cost and slower answers"],
  ["<b>Small language model</b> (for example Phi)", "The task is narrow, volume is high, cost or speed matters, or it must run on a device", "Weaker on complex, multistep problems"],
  ["<b>Code model</b> (for example the Codex models)", "Writing, changing or reviewing code, and coding agents", "Check the API: several Codex models work with the Responses API only"],
  ["<b>Multimodal model</b>", "The input includes images or documents with pictures, as well as text", "Images add input tokens, so they add cost"],
  ["<b>Reasoning model</b>", "The model should think through steps before answering", "Many do not accept temperature or top_p"]])}

<h3>2. Where the model runs</h3>
{table(["Question", "Serverless API", "Managed compute"], [
  ["Which models", "Foundry Models, from Azure and from selected partners", "Open-source, partner and custom models"],
  ["What you pay for", "Tokens, or reserved provisioned throughput", "Hours of GPU capacity"],
  ["Content filtering", "Built in", "Not built in: call Content Safety yourself"],
  ["When", "Use this whenever the model offers it", "The model is not available as serverless, such as one from Hugging Face"]])}
<p class="note">Serverless API is also where you choose a deployment type: global, data zone, regional, provisioned, batch or developer. That choice is exam guide line 6.</p>

<h3>3. Deploy it</h3>
<p>You can use the portal (open the model catalog, pick a model, select Deploy), Bicep, or the command line:</p>
{code("""az cognitiveservices account deployment create \\
  --name <foundry-resource> --resource-group <group> \\
  --deployment-name chat-small \\
  --model-name Phi-4-mini-instruct --model-format Microsoft --model-version 1 \\
  --sku-name GlobalStandard --sku-capacity 1""")}
<p><b>--deployment-name</b> is the name your code uses. <b>--sku-name</b> is the deployment type. <b>--sku-capacity</b> is how much quota the deployment gets.</p>

<h3>4. Connect and call it</h3>
{code("""from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

token = get_bearer_token_provider(DefaultAzureCredential(), "https://ai.azure.com/.default")
client = OpenAI(
    base_url="https://<resource>.services.ai.azure.com/api/projects/<project>/openai/v1",
    api_key=token,
)

r = client.responses.create(model="chat-small", input="Summarise this complaint: ...")
print(r.output_text)""")}
<p>Three things to remember: <b>model</b> takes the deployment name, the address ends in <b>/openai/v1</b>, and this address needs no api-version.</p>

<h3>5. Responses API or Chat Completions</h3>
{table(["", "Responses API", "Chat Completions"], [
  ["Call", "client.responses.create", "client.chat.completions.create"],
  ["Input", "input, and instructions for the system prompt", "messages, a list with roles"],
  ["Answer", "r.output_text", "r.choices[0].message.content"],
  ["History", "Can continue from an earlier response", "Stateless: you send the whole history each time"],
  ["Output limit", "max_output_tokens", "max_completion_tokens"],
  ["When", "New applications", "Existing code, or a model that does not support Responses"]])}
<p>If a deployment does not support the Responses API, the call returns <b>400 Model not supported</b>. Use Chat Completions for that model.</p>
<p>In Chat Completions, <b>finish_reason</b> tells you why the answer ended: <b>stop</b> means complete, <b>length</b> means it was cut off by the token limit, <b>content_filter</b> means content was removed, and <b>tool_calls</b> means the model wants a tool run.</p>

<h3>6. Send an image or a PDF to a multimodal model</h3>
{code("""r = client.responses.create(
    model="vision-deployment",
    input=[{"role": "user", "content": [
        {"type": "input_text", "text": "What damage is visible?"},
        {"type": "input_image", "image_url": "https://.../car.jpg", "detail": "high"},
    ]}],
)""")}
{table(["Setting", "What it means"], [
  ["<b>image_url</b>", "A web address, or the image itself encoded as base64. A file ID from the Files API also works"],
  ["<b>detail: low</b>", "Fewest tokens and fastest, but it can miss small details"],
  ["<b>detail: high</b>", "Reads fine details, costs more tokens and takes longer"],
  ["<b>detail: auto</b>", "The default: the model decides"],
  ["<b>input_file</b>", "Sends a PDF. The model must accept images, because it gets the text and a picture of each page. Under 50 MB"]])}

<div class="box"><h4>Mistakes that cost marks</h4><ul>
<li>Putting the model's catalog name in <b>model</b> when the deployment has a different name.</li>
<li>Choosing the largest model when the question stresses cost, speed or a simple task.</li>
<li>Choosing managed compute when the model is available as serverless and you want built-in content filtering.</li>
<li>Sending temperature to a reasoning model.</li>
</ul></div>
<p class="note">Source: <a href="{L}concepts/deployments-overview" target="_blank" rel="noopener">deployment overview</a> · <a href="{L}foundry-models/concepts/endpoints" target="_blank" rel="noopener">endpoints</a> · <a href="{L}openai/how-to/responses" target="_blank" rel="noopener">Responses API</a> · <a href="{L}openai/how-to/chatgpt" target="_blank" rel="noopener">Chat Completions</a>. Checked 7 December 2026. The code follows Learn samples and has not been run here.</p>
</section>'''


def html():
    return line17()
