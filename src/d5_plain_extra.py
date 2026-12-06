"""Plain-language lesson for Domain 5: Azure Document Intelligence models, custom models and containers.
Rules for this file: full sentences, every term defined before use, no analogies, no arrow chains in prose.
Facts were checked against Microsoft Learn (links in the closing note)."""
from d5_plain import node, flow

DI = "https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/"


def html():
    return """
<section class="plain" id="p-di">
<div class="eyebrow"><b>Lesson 7</b>Information extraction</div>
<h2>Document Intelligence: which model, and where to run it</h2>
<p><b>The problem.</b> Documents arrive as scans, photos and PDFs. Your code needs the text, the tables or named fields such as an invoice total, and it needs them in a form that code can read. Azure Document Intelligence (named Azure Document Intelligence in Foundry Tools in the current documentation) returns this as structured data. It offers many models, so the first job is to choose the right one. The second job is to decide where it runs: in the Azure cloud, or in a container on your own server. Lesson 5 explains when to choose Document Intelligence and when to choose Content Understanding. This lesson covers the models and containers inside Document Intelligence.</p>

<div class="box"><h4>Words used in this lesson</h4>
<dl class="gloss">
<dt>Model</dt><dd>The part of the service that analyzes a document. You pick a model by its model ID, for example prebuilt-invoice.</dd>
<dt>Prebuilt model</dt><dd>A model that Microsoft has already trained for a common document type. You send a document and get fields back, with no training on your side.</dd>
<dt>Custom model</dt><dd>A model that you train on your own documents.</dd>
<dt>Labeling</dt><dd>Marking, in sample documents, the values you want extracted, so that a custom model can learn them.</dd>
<dt>Classifier</dt><dd>A custom model that does not extract fields. It only says which type a document is.</dd>
<dt>Composed model</dt><dd>One model ID that stands for several custom models, so that the right one is used for each document.</dd>
<dt>Container</dt><dd>A packaged copy of the service that runs under Docker on your own computer or server.</dd>
<dt>Connected container</dt><dd>A container that sends usage counts to Azure for billing, but does not send your documents.</dd>
<dt>Disconnected container</dt><dd>A container that runs with no connection to Azure. It is billed through a purchased commitment plan.</dd>
</dl></div>

<h3>Choosing a model</h3>
""" + flow(
        node("Do you only need the text?", "Yes: the Read model.", "n1"),
        node("Do you need tables, selection marks or headings, but no named fields?", "Yes: the Layout model.", "n2"),
        node("Is it a common document type with a prebuilt model?", "Yes: that prebuilt model, such as invoice, receipt or ID.", "n3"),
        node("Is it your own form?", "Yes: a custom model. Use template for a fixed layout and neural for varied layouts.", "n4"),
        node("Many types in one file?", "Yes: a classifier, then a composed model.", "n5"),
    ) + """
<p class="note">Read each box in turn and stop at the first yes. A separate question, whether the service must run offline, is answered in the container section further down.</p>

<h3>Prebuilt models</h3>
<div class="tbl"><table><thead><tr><th>Model</th><th>Model ID</th><th>What it returns</th></tr></thead><tbody>
<tr><td>Read</td><td>prebuilt-read</td><td>Text lines and words, their positions, the detected languages and handwriting.</td></tr>
<tr><td>Layout</td><td>prebuilt-layout</td><td>Text, tables, selection marks, and structure such as titles, section headings, page headers and page footers.</td></tr>
<tr><td>Invoice</td><td>prebuilt-invoice</td><td>Customer name, billing address, due date, amount due, line items and other key data.</td></tr>
<tr><td>Receipt</td><td>prebuilt-receipt</td><td>Merchant name, dates, line items, quantities and totals, from printed and handwritten receipts.</td></tr>
<tr><td>ID document</td><td>prebuilt-idDocument</td><td>Key fields from US driver's licenses and from the biographical page of international passports.</td></tr>
<tr><td>Health insurance card</td><td>prebuilt-healthInsuranceCard.us</td><td>Key fields from US health insurance cards.</td></tr>
<tr><td>Contract</td><td>prebuilt-contract</td><td>Parties, jurisdictions, contract ID and title, for English-language contracts.</td></tr>
</tbody></table></div>
<p>Other prebuilt models in the 2024-11-30 version cover US tax forms, US mortgage documents, bank checks, bank statements, pay stubs, credit cards and marriage certificates. Several of these support English-language US documents only. The business card model is marked deprecated in the 2024-11-30 version. The general document model is no longer supported, because the layout model now offers all of its capabilities.</p>

<h3>Custom models</h3>
<p>To build a custom extraction model, you label a set of sample documents and train on them. You need only five examples of the same form or document type to get started. The two build modes differ in how much the layout of the documents may vary.</p>
<div class="tbl"><table><thead><tr><th></th><th>Custom template</th><th>Custom neural</th></tr></thead><tbody>
<tr><td><b>Documents it suits</b></td><td>Structured forms with a fixed, consistent visual layout</td><td>Structured, semi-structured and unstructured documents</td></tr>
<tr><td><b>Layout variations</b></td><td>Needs one model for each variation</td><td>One model can cover all variations</td></tr>
<tr><td><b>Training time</b></td><td>1 to 5 minutes</td><td>30 minutes to 12 hours. The default is 30 minutes, and paid training allows longer.</td></tr>
<tr><td><b>Overlapping fields</b></td><td>Not supported</td><td>Supported</td></tr>
<tr><td><b>How it works</b></td><td>Relies on the consistent visual template</td><td>A base model trained on a large collection of documents is adapted to your labeled data</td></tr>
</tbody></table></div>
<p>Learn advises starting with a neural model and checking whether it meets your needs. It also recommends neural over template, where the language is supported, for higher accuracy. A quick test for a fixed template is to remove all the entered data from your forms. If the blank forms look identical, the layout is consistent.</p>
<div class="tbl"><table><thead><tr><th>Kind of custom model</th><th>What it does</th><th>Key facts</th></tr></thead><tbody>
<tr><td>Custom classifier</td><td>Identifies the document type before extraction. It can handle a file that holds several documents, by classifying each one with its page range.</td><td>Needs at least two classes and at least five samples for each class.</td></tr>
<tr><td>Composed model</td><td>Lets one model ID route each document to the best custom model.</td><td>In the 2024-11-30 version you first train a classifier and extraction models, then compose them. The splitMode setting can be none, perPage or auto. You can set confidence thresholds for routing.</td></tr>
</tbody></table></div>
<p>A composed model is billed like the individual custom models, on the pages sent to extraction. In the 2024-11-30 version the classification of all pages in the file is also charged.</p>

<h3>Containers for private or disconnected sites</h3>
<p>Containers let you run the service in your own environment, for security or data governance needs. A container processes only the data given to it. Each container is started with three required values: the license acceptance (Eula set to accept), the Billing endpoint of an Azure resource, and that resource's ApiKey. Without all three the container does not start.</p>
<div class="tbl"><table><thead><tr><th></th><th>Connected container</th><th>Disconnected container</th></tr></thead><tbody>
<tr><td><b>Internet needed?</b></td><td>Yes, to report usage about every 10 to 15 minutes. If it cannot connect after 10 tries, it stops serving requests.</td><td>No.</td></tr>
<tr><td><b>Billing</b></td><td>By use, on the Azure resource whose key you supply.</td><td>By a purchased commitment plan. The resource uses the pricing tier named Commitment tier disconnected containers.</td></tr>
<tr><td><b>Access</b></td><td>Open to use.</td><td>You must first submit a request form and be approved. You then download a license file for the container.</td></tr>
<tr><td><b>Customer data sent to Microsoft?</b></td><td>No. Only billing information is sent.</td><td>No connection at all.</td></tr>
</tbody></table></div>
<div class="tbl"><table><thead><tr><th>API version</th><th>Models available as containers</th></tr></thead><tbody>
<tr><td>v4.0 (2024-11-30)</td><td>Read and Layout</td></tr>
<tr><td>v3.1 (2023-07-31)</td><td>Read, Layout, ID Document, Receipt and Invoice</td></tr>
<tr><td>v3.0 (2022-08-31)</td><td>Read, Layout, General Document, Business Card and Custom</td></tr>
</tbody></table></div>
<p>Some containers need a supporting container. For example, the Invoice container needs the Layout container, and the Custom Template container also needs Layout. The host must be an x64 computer, and the minimum for every container listed is 8 cores.</p>

<div class="box"><h4>Document Intelligence and Content Understanding</h4>
<p>Lesson 5 holds the full decision. The short version is that only Document Intelligence offers containers, so a requirement to run offline or on your own premises settles the choice. Return to <a href="#p5">Lesson 5</a> for the comparison table.</p></div>

<div class="box"><h4>Who provides what, and what you set</h4>
<div class="tbl"><table><thead><tr><th>Microsoft provides</th><th>You set or build</th></tr></thead><tbody>
<tr><td>Prebuilt models and the base model behind custom neural</td><td>The choice of model ID for each document type.</td></tr>
<tr><td>The training and labeling tools, including Document Intelligence Studio</td><td>The labeled sample documents, the build mode (template or neural), and the classifier and composed model if you have many types.</td></tr>
<tr><td>Container images</td><td>The Docker host, the Eula, Billing and ApiKey values, and for offline use the approval request and the commitment plan.</td></tr>
</tbody></table></div></div>

<div class="box"><h4>What the exam asks</h4><ul>
<li>"A remote site has no internet connection and must read standard invoices. What do you deploy?" A Document Intelligence Invoice container in disconnected mode. This needs an approved access request and a commitment plan.</li>
<li>"Invoices come from many suppliers with different layouts. You have a few labeled samples and want one model. Which?" A custom neural model. A template model would need one model for each layout.</li>
<li>"One PDF holds invoices and purchase orders mixed together, and each needs its own extraction model. What do you build?" A custom classifier, one extraction model for each type, and a composed model, using the 2024-11-30 version.</li>
<li>"You need all the text and tables from scanned reports, and no named fields. Which model?" The Layout model. Read returns text but no tables.</li>
</ul></div>

<div class="box trapbox"><h4>Mistakes to avoid</h4><ul>
<li>Thinking that a connected container works offline. It must reach Azure for billing, and it stops serving after 10 failed tries.</li>
<li>Assuming every prebuilt model has a container. The v4.0 containers are only Read and Layout. Invoice, Receipt and ID Document containers are in v3.1.</li>
<li>Choosing a template model for documents whose layout varies. Template needs a consistent visual layout.</li>
<li>Thinking Document Intelligence is deprecated. Version 4.0 is generally available. Only v3.0 and v2.1 are marked as retiring, and only the business card model is deprecated.</li>
<li>Using the general document model. It is no longer supported. Use layout.</li>
</ul></div>

<p class="note">Learn pages used:
<a href="{DI}model-overview" target="_blank" rel="noopener">document processing models</a> ·
<a href="{DI}train/custom-model" target="_blank" rel="noopener">custom models</a> ·
<a href="{DI}train/composed-models" target="_blank" rel="noopener">composed models</a> ·
<a href="{DI}containers/install-run" target="_blank" rel="noopener">install and run containers</a> ·
<a href="{DI}containers/disconnected" target="_blank" rel="noopener">disconnected containers</a> ·
<a href="{DI}faq" target="_blank" rel="noopener">Document Intelligence FAQ</a></p>
</section>
""".replace("{DI}", DI)
