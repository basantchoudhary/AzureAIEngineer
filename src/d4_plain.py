"""Plain-language lessons for Domain 4 (text analysis, translation and speech).
Rules for this file: full sentences, every term defined before use, no analogies, no arrow chains in prose.
Facts come from dom4.py, which was checked against Microsoft Learn."""

L = "https://learn.microsoft.com/en-us/azure/foundry/"
AS = "https://learn.microsoft.com/en-us/azure/ai-services/"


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
<div class="eyebrow"><b>Start here</b>Domain 4, in plain words</div>
<h2>Read these lessons first</h2>
<p class="lede">The cards further down are short notes for revision. They assume you already know the terms. These lessons explain the same material step by step, with pictures. <em>Read them in order, then do the practice bank.</em></p>
<div class="frame"><b>Why the old cards were hard to read.</b> They were written as compressed notes: arrows instead of sentences, terms used before they were explained, and comparisons to other products you may not remember. These lessons fix that. Each one starts with the problem, defines the words, shows a picture, then lists what the exam asks.</div>

<div class="box"><h4>Words used on this page</h4>
<dl class="gloss">
<dt>Structured output</dt><dd>An answer from a language model that follows a fixed shape you describe in advance, so that your code can read it without guessing. The shape is written as a JSON schema.</dd>
<dt>JSON schema</dt><dd>A written description of the fields an answer must have and the type of each field, for example a text field named "summary".</dd>
<dt>Entity</dt><dd>A specific thing named in text, such as a person, a place, an organisation, a date or a phone number.</dd>
<dt>PII</dt><dd>Personally identifiable information. This is data that can point to a real person, such as a name, a phone number or a card number.</dd>
<dt>Redaction</dt><dd>Replacing or hiding sensitive pieces of text so that the rest can still be stored or shared.</dd>
<dt>Azure Language</dt><dd>An Azure service with ready-made text analysis features such as PII detection and entity recognition. You send text and it returns results. You do not write a prompt.</dd>
<dt>Legacy feature</dt><dd>A feature that still works today but has a planned retirement date. Microsoft advises against starting new work on it.</dd>
<dt>Retirement</dt><dd>The date after which a service or feature stops working. A feature that is already retired must never be chosen.</dd>
<dt>Translator</dt><dd>The Azure service that translates text and documents between languages.</dd>
<dt>NMT</dt><dd>Neural machine translation. This is the classic translation engine inside Translator. It is the default.</dd>
<dt>Deployment</dt><dd>A language model that you have set up in Foundry and given a name, so that your apps can call it.</dd>
<dt>Glossary (in translation)</dt><dd>A list of terms you supply, with the exact translation each one must get, for example a product name that must stay unchanged.</dd>
<dt>Blob Storage</dt><dd>Azure's storage for files. Files are kept in named containers.</dd>
<dt>Speech to text</dt><dd>Turning spoken audio into written text. It is also called transcription.</dd>
<dt>Text to speech</dt><dd>Turning written text into spoken audio, using a computer voice.</dd>
<dt>Neural voice</dt><dd>A computer voice made by a neural network, which sounds natural. You choose one by its name, for example en-GB-SoniaNeural.</dd>
<dt>SSML</dt><dd>Speech Synthesis Markup Language. It is text with tags that tell a voice how to speak: how fast, how high, where to pause and how to pronounce a word.</dd>
<dt>Phrase list</dt><dd>A short list of words and names that you give to speech to text so that it recognises them more easily. It needs no training.</dd>
<dt>Custom speech</dt><dd>A speech to text model that you train on your own audio and text, so that it handles your special words and accents. It changes how speech is <em>recognised</em>.</dd>
<dt>Custom voice</dt><dd>A computer voice made for your brand from recordings you supply. It changes how speech is <em>spoken</em>. It is a limited access feature, which means Microsoft must approve your use first.</dd>
<dt>Voice Live</dt><dd>An Azure service that runs a whole spoken conversation for an agent: it listens, decides when the person has finished speaking, gets an answer from a model, and speaks it.</dd>
</dl></div>
</section>

<section class="plain" id="p1">
<div class="eyebrow"><b>Lesson 1</b>Analyse text</div>
<h2>Getting sentiment, topics and summaries as reliable JSON</h2>
<p><b>The problem.</b> A company receives thousands of claim emails. Your code needs, for each email, the policy number, the sentiment (how positive or negative it sounds), the topic and a short summary. If a language model writes these as free text, your code has to guess where each value is. Sometimes the model adds extra words or leaves out a field, and the code breaks. For new work, the way to get sentiment, topics, entities and summaries is to ask a language model and make it return JSON that matches a schema you wrote.</p>
""" + flow(
        node("1. Write the schema", "List every field and its type. In Python this can be a Pydantic model, which is a class that describes the fields."),
        node("2. Call the model", "Use <span class='k'>responses.parse</span> with <span class='k'>text_format</span> set to your model. Or send <span class='k'>response_format</span> with a JSON schema and <span class='k'>strict: true</span>.", "n2"),
        node("3. Read typed fields", "The answer is checked against the schema, so your code can rely on the fields. Handle the case where the model refuses to answer.", "n3"),
    ) + """
<div class="tbl"><table><thead><tr><th>Way of asking for JSON</th><th>What it guarantees</th></tr></thead><tbody>
<tr><td><b>Structured outputs with a JSON schema and strict mode</b></td><td>The answer matches your schema.</td></tr>
<tr><td>JSON mode</td><td>The answer is valid JSON, but it is <b>not</b> guaranteed to match your schema.</td></tr>
<tr><td>JSON mode with an example in the prompt</td><td>The same as JSON mode. The example is only a hint.</td></tr>
</tbody></table></div>
<div class="box"><h4>Rules for strict mode</h4><ul>
<li>Every property must be listed in <span class="k">required</span>.</li>
<li><span class="k">additionalProperties</span> must be <span class="k">false</span>, which means no extra fields are allowed.</li>
<li>If a field is optional, make its type nullable, which means it may be null. Do not leave it out of <span class="k">required</span>.</li>
</ul></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"A new service must return sentiment, topic and a two-line summary as JSON that code can rely on. What do you build on?" A language model with structured outputs and a JSON schema.</li>
<li>"In the Responses API, which method and argument turn a Pydantic model into checked output?" The method is <span class="k">responses.parse</span>, and the argument is <span class="k">text_format</span>. You then read <span class="k">output_parsed</span>.</li>
<li>"Which setting makes sure the reply has valid JSON that also matches your schema?" Strict mode with a JSON schema. JSON mode alone does not.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>When the question says that code must rely on the shape, JSON mode with an example is the tempting wrong answer. It only guarantees valid JSON, not your schema.</li>
<li>Azure Language sentiment analysis and summarisation are legacy features. Do not pick them for a new service. Lesson 2 gives the dates.</li>
<li>Asking for JSON in the prompt text is not enough. Use <span class="k">responses.parse</span> with a model.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d4-q23">d4-q23</a> · <a href="practice.html#Q-d4-c1">d4-c1</a> · <a href="{L}openai/how-to/structured-outputs" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>

<section class="plain" id="p2">
<div class="eyebrow"><b>Lesson 2</b>Analyse text</div>
<h2>Azure Language: what is still core, what is legacy, what is retired</h2>
<p><b>The problem.</b> Azure Language has many features, and Microsoft is retiring some of them. The exam likes to offer a feature that works today but is being retired as a wrong answer. You must know which features are core, which are legacy, and which are already gone. First, though, here is what the core features do.</p>
<div class="tbl"><table><thead><tr><th>Core feature</th><th>What it does</th></tr></thead><tbody>
<tr><td><b>PII detection</b></td><td>Finds personal data in text. It returns the entities it found and also <span class="k">redacted_text</span>, which is your text with that data hidden. No language model is needed. You call <span class="k">recognize_pii_entities</span> with your documents and a language, then use the redacted text in later steps. You can narrow what is hidden with <span class="k">categories_filter</span>.</td></tr>
<tr><td>Named entity recognition</td><td>Finds people, places, organisations and similar things in text. It finds them. It does not hide them.</td></tr>
<tr><td>Language detection</td><td>Says which language a piece of text is written in. It is often the step before translation.</td></tr>
<tr><td>Text Analytics for health</td><td>Finds medical entities and the relations between them.</td></tr>
<tr><td>Custom named entity recognition</td><td>Finds entity types that you define, after you train it on your own labelled examples.</td></tr>
</tbody></table></div>
<p class="note">To use these features, create a <span class="k">TextAnalyticsClient</span> that signs in with Microsoft Entra ID.</p>

<div class="box"><h4>Three statuses</h4>
""" + flow(
        node("Core", "Safe to use for new work. PII detection, named entities, language detection, health text, custom named entity recognition.", "n3"),
        node("Legacy", "Still works, but is due to retire. Do not choose it for new work.", "n4"),
        node("Retired", "Already stopped. Never choose it. LUIS retired on 31 March 2026.", "n5"),
    ) + """</div>
<div class="tbl"><table><thead><tr><th>Feature</th><th>Status</th><th>Retirement date</th></tr></thead><tbody>
<tr><td>LUIS (an older service for understanding what a user wants)</td><td>Retired</td><td>31 March 2026</td></tr>
<tr><td>Sentiment analysis and opinion mining</td><td>Legacy</td><td>31 March 2029</td></tr>
<tr><td>Key phrase extraction</td><td>Legacy</td><td>31 March 2029</td></tr>
<tr><td>Summarisation</td><td>Legacy</td><td>31 March 2029</td></tr>
<tr><td>Conversational language understanding (CLU)</td><td>Legacy</td><td>31 March 2029</td></tr>
<tr><td>Custom question answering</td><td>Legacy</td><td>31 March 2029</td></tr>
<tr><td>Custom text classification</td><td>Legacy</td><td>31 March 2029</td></tr>
<tr><td><b>Entity linking</b></td><td>Legacy</td><td><b>1 September 2028</b>, which is earlier than the others</td></tr>
</tbody></table></div>
<p class="note">Language Studio, the web tool for these features, is moving into Foundry. Language Studio itself retires on 20 March 2027.</p>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"Support transcripts must be stored with names, phone numbers and card numbers hidden, but addresses kept for routing. What do you use?" Language PII detection with a category filter. With default settings it would hide addresses as well.</li>
<li>"Is PII detection a legacy feature?" No. It is core.</li>
<li>"Which retires first, entity linking or key phrase extraction?" Entity linking, on 1 September 2028. Key phrase extraction retires on 31 March 2029.</li>
<li>"You need a new model that works out what a user intends. Do you use CLU?" No, CLU is legacy. The forward path is a language model with structured outputs, or an agent.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Do not use a language model to redact PII. Language already returns the redacted text.</li>
<li>Do not assume that all Language features are retiring. PII detection and named entities are core.</li>
<li>Do not forget that entity linking has its own, earlier date.</li>
<li>Named entity recognition finds entities. It does not redact them.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d4-n1">d4-n1</a> · <a href="practice.html#Q-d4-y1">d4-y1</a> · <a href="{AS}language-service/personally-identifiable-information/overview" target="_blank" rel="noopener">PII on Microsoft Learn</a> · <a href="{AS}language-service/overview" target="_blank" rel="noopener">Language overview on Microsoft Learn</a></p>
</section>

<section class="plain" id="p3">
<div class="eyebrow"><b>Lesson 3</b>Translate</div>
<h2>Translating text and documents</h2>
<p><b>The problem.</b> Translator can translate in two different ways, and it can handle a short piece of text or a whole file. A bad choice gives the wrong tone, loses a brand name, or loses the layout of a document. So you need to choose the engine first, then choose how the files are sent.</p>
<h3>Step 1: choose the engine for each target language</h3>
<p>The text translation API (version <span class="k">2026-06-06</span>, generally available) lets each target language name its own engine.</p>
""" + flow(
        node("Do you need a tone such as formal?", "Tone is only available with a language model.", "check"),
        node("Yes: use your LLM deployment", "Add <span class='k'>deployment_name</span> to the target. Then add <span class='k'>tone=&quot;formal&quot;</span>. You can also set gender.", "n2"),
        node("No: use NMT", "A target such as <span class='k'>TranslationTarget(language=&quot;hi&quot;)</span> uses NMT, the default engine, with the <span class='k'>general</span> category.", "n3"),
    ) + """
<div class="tbl"><table><thead><tr><th></th><th>NMT (default)</th><th>LLM deployment</th></tr></thead><tbody>
<tr><td><b>How you choose it</b></td><td>Name only the language</td><td>Add <span class="k">deployment_name</span> to the target</td></tr>
<tr><td><b>Tone</b></td><td>Ignored</td><td>Supported, for example formal</td></tr>
<tr><td><b>Needs your own model</b></td><td>No</td><td>Yes, a deployment</td></tr>
</tbody></table></div>
<ul>
<li>If you leave out the source language, Translator detects it for you.</li>
<li>Adaptive custom translation adjusts the output using reference sentence pairs, which are your sentences next to the translation you want. It does not need full training. You do not need custom training to get a tone.</li>
<li>To keep exact terms, such as a product name, use a glossary. Tone changes the style of the writing. It does not protect particular words.</li>
</ul>

<h3>Step 2: choose how the files are sent</h3>
<p>Document translation (version <span class="k">2026-03-01</span>, generally available) translates whole files and keeps the layout. It handles Word, PDF, PowerPoint and other formats. Glossaries work here too.</p>
""" + flow(
        node("How many files, and when?", "", "check"),
        node("One file, needed now", "Synchronous. Send the file in the request and get the translated file back in the same request.", "n2"),
        node("Many files, can wait", "Batch. Source and target containers in Blob Storage. The job runs in the background and you poll it.", "n3"),
    ) + """
<div class="box"><h4>The batch steps, in order</h4><ol>
<li>Create the source container, where the files are, and the target container, where the results go.</li>
<li>Give access to those containers, using the Translator resource's managed identity or a SAS, which is a link with built-in permission.</li>
<li>Start the batch job.</li>
<li>Poll the job until it finishes, then read the translated files from the target container.</li>
</ol></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"Claim letters must be translated into Hindi in a formal tone, choosing the engine per request. Which setup?" Text translation with an LLM deployment and the tone set.</li>
<li>"Product descriptions must keep the brand term 'ClaimSnap' exactly. What do you add?" A glossary.</li>
<li>"Every night, hundreds of Word files in Blob Storage must be translated into French and Spanish. Put the actions in order." Create the containers, give access, start the batch job, poll and read the results. Using synchronous translation for each file, or training custom speech, are the wrong actions.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>NMT ignores tone. A formal tone needs the LLM option.</li>
<li>Custom training is not needed for tone.</li>
<li>A language model does not always keep brand terms. A glossary enforces them.</li>
<li>Batch is the wrong mode when one file is needed in the same request.</li>
<li>Translating text that you extracted from a document loses the formatting. Use document translation.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d4-q24">d4-q24</a> · <a href="practice.html#Q-d4-n2">d4-n2</a> · <a href="practice.html#Q-d4-o1">d4-o1</a> · <a href="{AS}translator/whats-new" target="_blank" rel="noopener">Text translation on Microsoft Learn</a> · <a href="{AS}translator/document-translation/overview" target="_blank" rel="noopener">Document translation on Microsoft Learn</a></p>
</section>

<section class="plain" id="p4">
<div class="eyebrow"><b>Lesson 4</b>Speech</div>
<h2>Speech to text: choosing the mode, and improving accuracy</h2>
<p><b>The problem.</b> Audio comes in different shapes: one short phrase, a long live conversation, a single recorded file, or thousands of recordings. The Speech service has a separate mode for each. If you choose the wrong one, you get only part of the text, or you wait for a result that is not ready. Separately, speech to text often mishears special words, so you also need to know how to improve accuracy.</p>
<div class="box"><h4>Which mode?</h4>
""" + flow(
        node("One short phrase", "<span class='k'>recognize_once</span>. It stops at the first pause, after about 15 seconds at most.", "n1"),
        node("Live, long audio", "Continuous recognition. It keeps listening and returns text as people speak.", "n2"),
        node("One file, result quickly", "Fast transcription.", "n3"),
        node("Many stored files, result later", "Batch transcription. It reads files from storage URLs and runs in the background.", "n4"),
    ) + """</div>
<h3>Improving accuracy</h3>
""" + flow(
        node("Does the recogniser mishear words?", "", "check"),
        node("A few known names, fix needed now", "Add a <b>phrase list</b>. No training.", "n3"),
        node("Whole domain, accents, you have time and data", "Train <b>custom speech</b> on your audio and text.", "n4"),
    ) + """
<div class="tbl"><table><thead><tr><th>Feature</th><th>What it changes</th><th>Needs training</th></tr></thead><tbody>
<tr><td>Phrase list</td><td>Makes listed words and names more likely to be recognised</td><td>No</td></tr>
<tr><td>Custom speech</td><td>Improves recognition of domain terms and accents</td><td>Yes, with your audio and text</td></tr>
<tr><td>Custom voice</td><td>Changes how the computer <em>speaks</em>. It has nothing to do with recognition.</td><td>Needs recordings and approval</td></tr>
</tbody></table></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"You must transcribe recorded 20-minute claim calls overnight. A prototype using recognize_once returns only the first sentence. What do you switch to?" Batch transcription of the call files.</li>
<li>"Transcripts keep misspelling vehicle model names and local place names. Which feature helps?" Custom speech trained on your audio and terms.</li>
<li>"A call-centre app transcribes live calls and mishears 20 product names. You need a fix today with no training." A phrase list with the product names.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li><span class="k">recognize_once</span> on a long recording returns only one sentence. Do not fix it with a longer timeout.</li>
<li>Custom speech is not custom voice. Custom speech improves listening. Custom voice changes speaking.</li>
<li>When the question says "without training" or "today", the answer is a phrase list, not custom speech.</li>
<li>Batch transcription does not give its result in the same call. It is asynchronous.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d4-q25">d4-q25</a> · <a href="practice.html#Q-d4-q26">d4-q26</a> · <a href="practice.html#Q-d4-n3">d4-n3</a> · <a href="{AS}speech-service/overview" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>

<section class="plain" id="p5">
<div class="eyebrow"><b>Lesson 5</b>Speech</div>
<h2>Text to speech and SSML</h2>
<p><b>The problem.</b> A computer voice reading plain text may speak too fast, skip pauses or say a word wrongly. You need a way to control how the text is spoken. That is what SSML does. SSML is text with tags, so the same input always gives the same speech.</p>
""" + flow(
        node("1. Pick a neural voice", "Set <span class='k'>speech_synthesis_voice_name</span>, for example en-GB-SoniaNeural."),
        node("2. Choose the call", "Plain text uses <span class='k'>speak_text_async</span>. SSML markup uses <span class='k'>speak_ssml_async</span>.", "check"),
        node("3. Set the output format", "Pick the audio format that suits your channel."),
    ) + """
<div class="tbl"><table><thead><tr><th>SSML tag</th><th>What it controls</th></tr></thead><tbody>
<tr><td>&lt;prosody rate pitch&gt;</td><td>How fast and how high the voice speaks. For example, <span class="k">rate="-20%"</span> speaks more slowly.</td></tr>
<tr><td>&lt;break time&gt;</td><td>A pause of a length you choose.</td></tr>
<tr><td>&lt;phoneme&gt;</td><td>The exact pronunciation of a word.</td></tr>
<tr><td>&lt;say-as&gt;</td><td>How to read a value, such as a number, a date or a spelled-out word.</td></tr>
</tbody></table></div>
<ul>
<li>Custom voice is your own brand voice. It is limited access, so approval is needed.</li>
<li>Speech translation, which listens in one language and gives text in another, uses a <span class="k">TranslationRecognizer</span>. You choose each target with <span class="k">add_target_language</span>.</li>
</ul>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"Complete the code to speak a reply slowly with a chosen neural voice." The tag is <span class="k">prosody</span> with a <span class="k">rate</span>, and the call is <span class="k">speak_ssml_async</span>.</li>
<li>"Does speak_ssml_async let you change speaking rate?" Yes, with the prosody tag.</li>
<li>"Does custom voice need approval?" Yes, because it is a limited access feature.</li>
<li>"Does batch transcription return its results in the same HTTP call?" No. It is asynchronous.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>If you send SSML to <span class="k">speak_text_async</span>, the voice reads the tags out loud as text. Use <span class="k">speak_ssml_async</span>.</li>
<li>Custom voice changes the output voice. It does not change recognition.</li>
<li>Content filters do not apply to audio models such as gpt-realtime.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d4-c2">d4-c2</a> · <a href="practice.html#Q-d4-y2">d4-y2</a> · <a href="{AS}speech-service/speech-synthesis-markup" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>

<section class="plain" id="p6">
<div class="eyebrow"><b>Lesson 6</b>Speech</div>
<h2>Voice agents with Voice Live</h2>
<p><b>The problem.</b> A voice agent that talks with customers on the phone has to do several jobs at once. It must listen, work out when the person has finished, ask a model for an answer, speak it, and stop talking if the person interrupts. You can join separate services for each job, but then you have more parts to connect and more delay. Voice Live is one managed service that runs this whole spoken loop.</p>
<div class="box"><h4>Two ways to build it</h4>
""" + flow(
        node("Chain separate services", "Continuous recognition, then a model deployment, then neural text to speech. It works, but it is three services to connect.", "n4"),
        node("Voice Live", "One service for listening, turn-taking and speaking. It is the answer when the question asks for the fewest parts and low latency.", "n3"),
    ) + """</div>
""" + flow(
        node("1. Open a session", "Voice Live uses a WebSocket connection."),
        node("2. Choose model and voice", "Pick the model and the voice."),
        node("3. Stream audio both ways", "Audio goes in and out together. It handles interruptions.", "n3"),
    ) + """
<div class="box"><h4>What Voice Live provides</h4><ul>
<li>Noise suppression and echo cancellation.</li>
<li>Semantic turn detection, which works out from the meaning of what is said when the person has finished their turn.</li>
<li>Avatars and telephony integrations.</li>
<li><span class="k">gpt-realtime</span> is generally available.</li>
<li>Content filters do not apply to audio models.</li>
</ul></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"A bank's voice agent must talk on the phone with low latency, allow interruptions and use a formal register. Use the fewest services. Does Voice Live with telephony integration, with the register set in the agent's instructions, meet the goal?" Yes. Interruptions, low latency and phone calls are covered, and register is set in the instructions.</li>
<li>"Does chaining continuous recognition, a model and neural text to speech meet the goal?" No. It works, but it uses three services, not the fewest.</li>
<li>"Does batch transcription of recorded calls with a text message reply meet the goal?" No. Batch is offline, and the goal is a live conversation.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Chaining three services is the tempting runner-up when the question says low latency and fewest parts.</li>
<li>Working is not the same as meeting the goal. Check the goal for "fewest services".</li>
<li>Do not expect content filters to apply to audio models.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d4-s1">d4-s1</a> · <a href="practice.html#Q-d4-s2">d4-s2</a> · <a href="practice.html#Q-d4-s3">d4-s3</a> · <a href="{AS}speech-service/voice-live" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>
""".replace("{L}", L).replace("{AS}", AS)
    return glossary
