"""Plain-language lessons for Domain 5 (information extraction: search, grounding, document extraction).
Rules for this file: full sentences, every term defined before use, no analogies, no arrow chains in prose.
Facts come from dom5.py, which was checked against Microsoft Learn."""

L = "https://learn.microsoft.com/en-us/azure/foundry/"
AS = "https://learn.microsoft.com/en-us/azure/ai-services/"
SR = "https://learn.microsoft.com/en-us/azure/search/"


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
<div class="eyebrow"><b>Start here</b>Domain 5, in plain words</div>
<h2>Read these lessons first</h2>
<p class="lede">The cards further down are short notes for revision. They assume you already know the terms. These lessons explain the same material step by step, with pictures. <em>Read them in order, then do the practice bank.</em></p>
<div class="frame"><b>Why the old cards were hard to read.</b> They were written as compressed notes: arrows instead of sentences, terms used before they were explained, and comparisons to other products you may not remember. These lessons fix that. Each one starts with the problem, defines the words, shows a picture where it helps, then lists what the exam asks.</div>

<div class="box"><h4>Words used on this page</h4>
<dl class="gloss">
<dt>Grounding</dt><dd>Making an AI answer from your own documents, so that what it says can be traced back to a source instead of being made up.</dd>
<dt>Azure AI Search</dt><dd>An Azure service that stores your content in a searchable form and answers search queries quickly.</dd>
<dt>Index</dt><dd>The searchable store inside Azure AI Search. It holds documents made of fields, and queries run against it.</dd>
<dt>Field</dt><dd>One named piece of a document in an index, such as a title, a region, or a list of numbers that describes meaning.</dd>
<dt>Data source</dt><dd>The place your original files live, such as Blob storage, a SQL database, Cosmos DB or OneLake.</dd>
<dt>Indexer</dt><dd>A part of Azure AI Search that reads content from a data source and loads it into an index. It can run on a schedule and pick up changes.</dd>
<dt>Skillset</dt><dd>A list of processing steps, called skills, that the indexer runs on the content before it is stored. Examples are reading text from images or splitting text.</dd>
<dt>Skill</dt><dd>One processing step in a skillset.</dd>
<dt>OCR</dt><dd>Optical character recognition. It reads the text that appears inside an image or a scanned page.</dd>
<dt>Chunk</dt><dd>A short piece cut from a long document, so that a search can return the one part that answers the question instead of the whole file.</dd>
<dt>Embedding</dt><dd>A list of numbers that represents the meaning of a piece of text. Texts with similar meaning get similar numbers.</dd>
<dt>Vector search</dt><dd>A search that compares embeddings, so it finds text with a similar meaning even when the words differ.</dd>
<dt>Keyword search</dt><dd>A search that matches the words in the query against the words in the documents. It is also called full-text search.</dd>
<dt>Hybrid search</dt><dd>A search that runs keyword search and vector search together and merges the two result lists.</dd>
<dt>Semantic ranker</dt><dd>A step that reads the top results of a search and puts them in a better order based on meaning. It can also return captions and answers.</dd>
<dt>Vectorizer</dt><dd>A setting on the index that turns query text into an embedding when a query arrives.</dd>
<dt>Analyzer</dt><dd>In Content Understanding, a definition that says which fields to pull from a file. It is not the same as a text analyzer that splits words inside Azure AI Search.</dd>
<dt>Knowledge source</dt><dd>One place of content that a knowledge base can read, such as an index, a Blob container, OneLake or the web.</dd>
<dt>Knowledge base</dt><dd>A named object that reads from one or more knowledge sources and returns passages to an agent.</dd>
<dt>MCP endpoint</dt><dd>A web address that follows the Model Context Protocol, a standard way for an agent to call a tool. A knowledge base is offered to agents this way.</dd>
<dt>Managed identity</dt><dd>An identity that Azure creates for a service or project, so that it can sign in to other Azure services without anyone storing a password.</dd>
<dt>Container</dt><dd>A packaged copy of a service that you run on your own computer or server. It can run with no internet connection if you license it for that.</dd>
</dl></div>
</section>

<section class="plain" id="p1">
<div class="eyebrow"><b>Lesson 1</b>Build the search index</div>
<h2>How files become a searchable index</h2>
<p><b>The problem.</b> An AI app that answers from your documents cannot read thousands of files each time someone asks a question. The files must first be read, cut into chunks, turned into searchable form and stored. Azure AI Search does this with a pipeline that you configure, so you do not write the code for each step yourself.</p>
""" + flow(
        node("Data source", "Where the files live: Blob, SQL, Cosmos DB, OneLake and others."),
        node("Indexer", "Reads the content from the data source. It can run on a schedule and pick up changes.", "n2"),
        node("Skillset", "Reads and lays out the file, splits the text into chunks, and creates an embedding for each chunk.", "n3"),
        node("Index projections", "Write one index document for each chunk.", "check"),
        node("Index", "Holds the chunks. Queries run here.", "n5"),
    ) + """
<p class="note">The picture shows the indexing pipeline. It runs before any user asks anything.</p>
<div class="box"><h4>Skills you can put in a skillset</h4>
<div class="tbl"><table><thead><tr><th>Skill</th><th>What it does</th></tr></thead><tbody>
<tr><td>OCR</td><td>Reads text from images and scanned pages.</td></tr>
<tr><td>Document Layout</td><td>Reads the structure of a document, such as headings and tables.</td></tr>
<tr><td>Content Understanding skill (generally available)</td><td>Uses Content Understanding to read and extract content from files.</td></tr>
<tr><td>Text Split</td><td>Cuts long text into chunks.</td></tr>
<tr><td>Azure OpenAI Embedding</td><td>Creates an embedding for each chunk.</td></tr>
<tr><td>GenAI Prompt</td><td>Asks a language model to write something about the content during indexing.</td></tr>
<tr><td>Web API skill</td><td>Calls a web address that you provide. This is how you add your own code to the pipeline, for example an Azure Function.</td></tr>
</tbody></table></div></div>
<div class="box"><h4>Why index projections matter</h4>
<p>One source file, such as a long PDF, becomes many chunks. Index projections are the setting that maps one source file to many chunk documents in the index. Without them, the whole file would be stored as a single document.</p></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"The pipeline must call your own Python function to mask account numbers before chunks are stored. What do you add to the skillset?" A Web API custom skill. A GenAI Prompt skill uses a language model, but here you need your own fixed code.</li>
<li>"You are setting up integrated vectorization for PDFs in Blob storage. In what order do you configure the parts?" Create the data source, then the index with a vector field and a vectorizer, then the skillset with Text Split and an embedding skill, then the indexer that links the data source, skillset and index, and finally run the indexer and check the document count. The indexer comes last because it refers to the other three.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>The semantic ranker is not a stage of the indexing pipeline. It runs later, when a query arrives.</li>
<li>Custom code in the pipeline means a Web API custom skill, not a prompt.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d5-o1">d5-o1</a> · <a href="practice.html#Q-d5-n1">d5-n1</a> · <a href="{SR}cognitive-search-concept-intro" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>

<section class="plain" id="p2">
<div class="eyebrow"><b>Lesson 2</b>Build the search index</div>
<h2>Fields, and how vectors get into the index</h2>
<p><b>The problem.</b> An index does not guess what you want to do with each field. You decide, field by field, whether it can be searched, used as a filter, counted in a sidebar, sorted, or returned to the user. For meaning-based search you must also add a field that holds embeddings, and a way to create embeddings both when content is indexed and when a query arrives.</p>
<div class="box"><h4>Field attributes</h4>
<div class="tbl"><table><thead><tr><th>Attribute</th><th>What it allows</th></tr></thead><tbody>
<tr><td>searchable</td><td>The field can be matched by full-text search.</td></tr>
<tr><td>filterable</td><td>Results can be restricted by the field's value, for example region equals EU.</td></tr>
<tr><td>facetable</td><td>The service can count results per value, for example a count per product type shown in a sidebar.</td></tr>
<tr><td>sortable</td><td>Results can be ordered by the field.</td></tr>
<tr><td>retrievable</td><td>The field's value can be returned in the results.</td></tr>
<tr><td>key</td><td>Marks the one key field of the index.</td></tr>
</tbody></table></div></div>
<div class="box"><h4>Setting up vectors</h4>
""" + flow(
        node("Vector field", "A field with a set number of dimensions (the length of each embedding), and a vector profile that says how to search it.", "n1"),
        node("Embedding skill", "Used while indexing. It creates the embedding for each chunk.", "n2"),
        node("Vectorizer", "Used while querying. It turns the query text into an embedding.", "n3"),
    ) + """
<p class="note">Together, the embedding skill and the vectorizer are called integrated vectorization. The service creates embeddings for you, both at indexing time and at query time.</p></div>
<div class="box"><h4>Two ways to search vectors</h4>
<div class="tbl"><table><thead><tr><th>Method</th><th>Result</th><th>Speed</th></tr></thead><tbody>
<tr><td>HNSW</td><td>Approximate nearest neighbours. It may miss a very close match.</td><td>Fast</td></tr>
<tr><td>Exhaustive KNN</td><td>Exact nearest neighbours, because it compares against every vector.</td><td>Slow</td></tr>
</tbody></table></div>
<p class="note">By default, a filter on a vector query is applied before the vector search runs. This is called a pre-filter.</p></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"Users must filter results by region and see counts per product type in a sidebar. Which two attributes do you need?" The filterable attribute on region and the facetable attribute on product type. Searchable only allows full-text matching.</li>
<li>"Your app sends query text and wants the search service to embed it at query time. Searches using VectorizableTextQuery fail. What is missing?" A vectorizer defined on the index.</li>
<li>"True or false: HNSW returns exact nearest neighbours." False. It is approximate. Exhaustive KNN is exact.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Having an embedding skill but no vectorizer. Indexing works, but text vector queries fail.</li>
<li>Expecting to change a field's attributes later. This usually means rebuilding the index.</li>
<li>Thinking filters and facets come from the searchable attribute. Filters need filterable and facets need facetable.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d5-q27">d5-q27</a> · <a href="practice.html#Q-d5-y1">d5-y1</a> · <a href="practice.html#Q-d5-m1">d5-m1</a> · <a href="{SR}vector-search-integrated-vectorization" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>

<section class="plain" id="p3">
<div class="eyebrow"><b>Lesson 3</b>Query and connect to agents</div>
<h2>The four ways to query an index</h2>
<p><b>The problem.</b> Different questions need different kinds of search. A person who types an exact part number needs the words matched exactly. A person who describes a problem in their own words needs the meaning matched. The quality of what the AI answers depends on what the search returns, so you must choose the right query type.</p>
<div class="cgrid">
<div>""" + node("Keyword", "Matches the exact words, using a scoring method called BM25. Best for exact IDs and codes. It misses paraphrases.", "n1") + """</div>
<div>""" + node("Vector", "Matches meaning by comparing embeddings. Best for paraphrased questions. It can miss exact codes.", "n2") + """</div>
<div>""" + node("Hybrid", "Runs keyword and vector together and merges the two lists with Reciprocal Rank Fusion. Best when questions mix both.", "n3") + """</div>
<div>""" + node("Semantic ranker", "Added on top of a search. It reorders the top 50 results by meaning and can return captions and answers. Set query_type to semantic.", "n5") + """</div>
</div>
<p class="note">The picture shows the four options side by side. The first three decide which documents are found. The fourth only changes the order of documents already found.</p>
<div class="box"><h4>How to choose</h4>
<div class="tbl"><table><thead><tr><th>The questions look like</th><th>Use</th></tr></thead><tbody>
<tr><td>Exact IDs or codes only</td><td>Keyword search</td></tr>
<tr><td>Paraphrased wording</td><td>Vector search</td></tr>
<tr><td>A mix of exact codes and paraphrased wording</td><td>Hybrid search</td></tr>
<tr><td>A mix, and the order of the top results matters</td><td>Hybrid search, and add the semantic ranker</td></tr>
</tbody></table></div></div>
<div class="box"><h4>Two kinds of vector query in code</h4>
<div class="tbl"><table><thead><tr><th>Class</th><th>You send</th><th>Needs</th></tr></thead><tbody>
<tr><td>VectorizableTextQuery</td><td>Text. The service creates the embedding.</td><td>A vectorizer on the index</td></tr>
<tr><td>VectorizedQuery</td><td>An embedding that you already created yourself</td><td>Nothing extra</td></tr>
</tbody></table></div>
<p class="note">To restrict results, add an OData filter, for example filter="region eq 'EU'". The field must be filterable. A scoring profile is a separate feature that boosts results by field value or by how recent they are.</p></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"Policy questions mix exact clause numbers with paraphrased wording. You want the best grounding results. Which approach fits?" Hybrid search reranked by the semantic ranker.</li>
<li>"Complete the code for a keyword-plus-vector query on text you already embedded yourself, filtered to one region." Use VectorizedQuery for the vector and the filter parameter for the region.</li>
<li>"Which merge method does hybrid search use?" Reciprocal Rank Fusion.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Believing the semantic ranker can find documents that keyword search missed. It only reorders what was already returned.</li>
<li>Using pure vector search for questions that contain exact codes. It can miss them.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d5-q28">d5-q28</a> · <a href="practice.html#Q-d5-c1">d5-c1</a> · <a href="{SR}hybrid-search-overview" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>

<section class="plain" id="p4">
<div class="eyebrow"><b>Lesson 4</b>Query and connect to agents</div>
<h2>Giving an agent a knowledge base, and who may use the search service</h2>
<p><b>The problem.</b> An agent often needs facts from more than one place, such as an index and a Blob container. You do not want to write the retrieval code for each place. A knowledge base gathers the sources behind one object and returns passages to the agent. Because it reads real data, the identities involved must have the right access, and no more than they need.</p>
""" + flow(
        node("Knowledge sources", "Index, Blob, OneLake, web and others.", "n1"),
        node("Knowledge base", "Retrieves across the sources. It was called a knowledge agent until November 2025.", "n2"),
        node("MCP endpoint", "The agent connects here, using the project's managed identity. The tool is knowledge_base_retrieve.", "n3"),
        node("Agent", "Receives passages and uses them to answer.", "n5"),
    ) + """
<div class="box"><h4>What is generally available</h4>
<div class="tbl"><table><thead><tr><th>Feature</th><th>Status</th></tr></thead><tbody>
<tr><td>Extractive retrieval, which returns passages taken from the sources</td><td>Generally available</td></tr>
<tr><td>Query planning, answer synthesis and reasoning effort</td><td>Preview</td></tr>
</tbody></table></div></div>
<div class="box"><h4>Who gets which Azure AI Search role</h4>
<div class="tbl"><table><thead><tr><th>The identity needs to</th><th>Role</th></tr></thead><tbody>
<tr><td>Run queries only</td><td>Search Index Data Reader</td></tr>
<tr><td>Load documents into an index</td><td>Search Index Data Contributor</td></tr>
<tr><td>Create indexes and indexers</td><td>Search Service Contributor</td></tr>
</tbody></table></div>
<ul>
<li>Turn on role-based access on the search service. After that you can disable API keys.</li>
<li>Indexers reach data sources with the search service's managed identity.</li>
<li>For private data, use private endpoints and shared private links.</li>
</ul></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"An agent must use an existing knowledge base over a search index and a Blob container. You are using only generally available features. What do you configure?" The knowledge base's MCP endpoint with extractive retrieval.</li>
<li>"An app's managed identity must run queries against an index and do nothing else. Which role?" Search Index Data Reader.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Choosing answer synthesis when the question says generally available features only. It is in preview.</li>
<li>Choosing file search for organisational knowledge. The knowledge base is the right tool.</li>
<li>Giving Search Service Contributor to something that must read data. That role manages objects, but it cannot query data.</li>
<li>Forgetting that an agent's Search tool is called by the project's identity, so that identity needs the right Search roles.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d5-q30">d5-q30</a> · <a href="practice.html#Q-d5-s1">d5-s1</a> · <a href="practice.html#Q-d5-n2">d5-n2</a> · <a href="{L}agents/concepts/what-is-foundry-iq" target="_blank" rel="noopener">Microsoft Learn: knowledge bases</a> · <a href="{SR}search-security-rbac" target="_blank" rel="noopener">Microsoft Learn: search roles</a></p>
</section>

<section class="plain" id="p5">
<div class="eyebrow"><b>Lesson 5</b>Extract from documents</div>
<h2>Content Understanding or Document Intelligence?</h2>
<p><b>The problem.</b> Azure has two services for pulling data out of documents. Document Intelligence is the established service, with ready-made models for standard forms and custom models that you train on labelled examples. Content Understanding is the newer service, where you describe the fields you want and a language model finds them. Neither is the right answer for every job. The conditions in the question decide.</p>
<div class="box"><h4>Decision picture</h4>
""" + flow(
        node("Must it run offline or on your own premises?", "Yes: use a Document Intelligence container.", "check"),
        node("Is it a standard form, such as an invoice, receipt or ID?", "Yes: use a Document Intelligence prebuilt model.", "n2"),
        node("Are the layouts varied, with no time to label samples, or is the output for search (RAG)?", "Yes: use Content Understanding.", "n3"),
    ) + """
<p class="note">Read the questions from left to right and stop at the first yes.</p></div>
<div class="tbl"><table><thead><tr><th></th><th>Document Intelligence</th><th>Content Understanding</th></tr></thead><tbody>
<tr><td><b>Best for</b></td><td>Standard forms, custom models trained on labelled samples, and offline containers</td><td>Multimodal content, search and RAG, and fields that you define yourself</td></tr>
<tr><td><b>Offline</b></td><td>Yes, in containers</td><td>No. It is cloud-only.</td></tr>
<tr><td><b>Needs labelled samples</b></td><td>Custom models do</td><td>No</td></tr>
<tr><td><b>Language model</b></td><td></td><td>Uses your language model deployments. The read and layout analyzers do not need them.</td></tr>
<tr><td><b>Status</b></td><td>Version 4.0 is generally available and is not deprecated</td><td>Newer service</td></tr>
</tbody></table></div>
<div class="box"><h4>Two kinds of custom Document Intelligence model</h4>
<div class="tbl"><table><thead><tr><th>Model</th><th>Use it when</th></tr></thead><tbody>
<tr><td>Custom template</td><td>The layout is fixed and always the same.</td></tr>
<tr><td>Custom neural</td><td>The documents are structured but the layout varies. As few as 5 labelled samples can be enough.</td></tr>
</tbody></table></div></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"A remote site has no internet connection and must extract fields from standard invoices. Which service do you deploy?" Document Intelligence in a container.</li>
<li>"Does a Content Understanding custom analyzer meet the goal of on-site extraction with no cloud calls?" No. Content Understanding is cloud-only.</li>
<li>"Does an Azure AI Search indexer with the OCR skill meet that same goal?" No. Search is a cloud service that builds an index. It does not return invoice fields on-site.</li>
<li>"True or false: Document Intelligence is deprecated." False. Version 4.0 is generally available.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Choosing the newest service every time. It fails when the question says offline.</li>
<li>Thinking a custom neural model needs no labels. It still needs labelled samples.</li>
<li>Thinking the prebuilt layout analyzer in Content Understanding needs a language model deployment. It does not.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d5-q29">d5-q29</a> · <a href="practice.html#Q-d5-y2">d5-y2</a> · <a href="practice.html#Q-d5-s1">d5-s1</a> · <a href="practice.html#Q-d5-s2">d5-s2</a> · <a href="practice.html#Q-d5-s3">d5-s3</a> · <a href="{AS}content-understanding/choosing-right-ai-tool" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>

<section class="plain" id="p6">
<div class="eyebrow"><b>Lesson 6</b>Extract from documents</div>
<h2>Content Understanding analyzers and their field methods</h2>
<p><b>The problem.</b> When you ask a language model to read a document, you want the same fields every time, in a form that code can use, and you want to know how sure the service is and where in the document each value came from. An analyzer is the definition that gives you this. You list the fields you want, and the analyzer returns each value with a confidence score and its source location.</p>
""" + flow(
        node("Choose a base", "Start from a prebuilt analyzer such as prebuilt-document, or start blank.", "n1"),
        node("Add fields", "For each field give a name, a type and a method.", "n2"),
        node("Analyze", "The call is long-running, so you poll until it finishes.", "n3"),
        node("Read results", "Each value comes with a confidence score and its source location.", "n5"),
    ) + """
<div class="box"><h4>The three methods</h4>
<div class="tbl"><table><thead><tr><th>Method</th><th>What the field gets</th><th>Use it when</th></tr></thead><tbody>
<tr><td>extract</td><td>A value copied exactly as it appears in the document</td><td>The value must appear word for word, such as a total or a date</td></tr>
<tr><td>generate</td><td>A value written by the model, such as a summary</td><td>You want new text, not a copy</td></tr>
<tr><td>classify</td><td>One label from a fixed set of categories that you list</td><td>Code must receive an exact label, such as invoice, receipt or contract</td></tr>
</tbody></table></div>
<p class="note">A field definition looks like this: a field named total with type number and method extract, and a field named doc_kind with type string, method classify, and the list of categories.</p></div>
<div class="box"><h4>Using confidence</h4>
<p>Each result includes a confidence score. You can send results with low confidence to a person to check, and let high-confidence results go straight through.</p></div>
<div class="box"><h4>What the exam asks</h4><ul>
<li>"An analyzer must label each document as invoice, receipt or contract and route it. What do you define?" A field that uses the classify method with the three categories.</li>
<li>"Complete the field so the total is copied exactly from the document." Set the method to extract. For the document type field with a fixed list, set the method to classify.</li>
<li>"How do you read the result of an analyze call?" The call is long-running, so you poll until it completes.</li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Using generate when the value must appear exactly as in the document. A generated field is written by the model and is not copied. Use extract.</li>
<li>Using generate for a label. The text may not match your categories, so code that routes on it can fail. Use classify.</li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d5-n3">d5-n3</a> · <a href="practice.html#Q-d5-c2">d5-c2</a> · <a href="{AS}content-understanding/overview" target="_blank" rel="noopener">Microsoft Learn</a></p>
</section>
""".replace("{L}", L).replace("{AS}", AS).replace("{SR}", SR)
    return glossary
