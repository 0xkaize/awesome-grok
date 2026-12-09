[Awesome Grok](../README.md) / [Resource library](README.md)

# Coding, the API and integrations

For a first project, choose one model your account can access and one small input with a known answer. Reading a cookbook is free. Running its hosted calls may incur charges.

### [Make your first API request](https://docs.grok.com/developers/quickstart)

**Official quickstart** · G007

Choose the Bash or Python tab under the first request. Identify the endpoint, authentication header and response text.

### [Python SDK examples](https://github.com/xai-org/xai-sdk-python/tree/main/examples)

**Official code directory** · G008

Open the synchronous chat example first, then compare it with a streaming or structured-output example. Check current model availability before running old code.

### [xAI cookbook](https://github.com/xai-org/xai-cookbook)

**Official example repository** · G009

Choose a single example folder and read its setup and license. Some projects require extra credentials or a local runtime.

### [Grok Build terminal UI](https://docs.grok.com/build/overview)

**Coding-agent guide** · G012

Start a session inside a small project. Ask for a walkthrough of one function, then compare the answer with its callers.

### [Project rules in AGENTS.md](https://docs.grok.com/build/features/project-rules)

**Grok Build reference** · G065

Record the actual test command and a project convention. Open a fresh session and check whether the agent can find them.

### [Reviewing code with Grok Build](https://docs.grok.com/build/agents-window/guides/code-review)

**Review guide** · G068

Run through the review workflow on a small diff and trace one finding to a changed line and a failing input.

### [Function calling](https://docs.grok.com/developers/tools/function-calling)

**Official API guide** · G028

Follow the handoff from a model’s structured request to application code. Check where arguments are validated and results are returned.

### [xAI provider for the AI SDK](https://ai-sdk.dev/providers/ai-sdk-providers/xai)

**Vercel · TypeScript integration** · G038

Use the provider setup and tool examples when adding Grok to a TypeScript application. Select the model from your account.

### [ChatXAI implementation](https://github.com/langchain-ai/langchain/blob/master/libs/partners/xai/langchain_xai/chat_models.py)

**LangChain · Python integration** · G037

Read the provider class and initialization parameters when adapting an existing LangChain application.

### [xAI Grok Chat Model node](https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.lmchatxaigrok/)

**n8n · workflow integration** · G075

Open the credential setup from the node page. Connect the model to a small manual workflow and inspect the first result.

### [Published Grok prompts](https://github.com/xai-org/grok-prompts)

**Official prompt repository** · G042

Compare templates for different product contexts. Check the commit date when studying how behavior is configured.

### [Refund agent with human approval](https://docs.grok.com/cookbook/examples/refund-agent-human-approval)

**API cookbook** · G083

Follow the proposed action through approval to execution. Use sample records to examine what happens after a rejection.

### [Return a schema-shaped answer](https://docs.grok.com/developers/model-capabilities/text/structured-outputs)

**Official Responses API guide** · G127

Compare JSON-object mode and a named JSON Schema. Try a required integer field, then check its value against a result you computed independently.

### [Use xAI through Pydantic AI](https://pydantic.dev/docs/ai/models/xai/)

**Pydantic AI · Python provider** · G128

Start with model setup. The X Search example shows how to include the underlying search output when your application needs to inspect the posts programmatically.
