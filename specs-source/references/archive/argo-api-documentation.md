# Argo Gateway API Documentation

_Last updated: July 15, 2025 (mtd)_

## Introduction

The Argo Gateway API provides centralized, consistent, and data-secure programmable access to multiple Large Language Models (LLMs) available exclusively for internal users and applications at Argonne. Through a straightforward “LLM-as-a-service” interface, we can better facilitate scientific research, enable advanced operational integrations, and lower the barriers to entry of leveraging LLMs within the national laboratory regulatory ecosystem while simplifying the usage, management, maintenance, and transparency of generative AI across the lab.

The gateway API for Argo is currently available as a stable release in our production environment (“prod”). This release contains all recent features, including:

1. Ability to pass the full “messages” object with turn-by-turn conversation elements
2. All available OpenAI LLM inference and embedding models
3. Additional error handling and reporting of incorrect call structures and values
4. A new API docs interface for testing individual calls

We will continue to develop new features within our development environments (“dev”, “test”) that will include the latest features and enhancements implemented for testing before releasing to prod. We now strongly recommend switching your existing calls to the production environment and no longer routinely use dev or test, unless you are helping evaluate new functionality.

Please refer to the table of contents on the right side of this document for navigation → → →

---

## Argo Gateway API deployed to production!

All latest stable features are now available in production.

Update your endpoints to:

- Chat Completion:  
  `https://apps.inside.anl.gov/argoapi/api/v1/resource/chat/`
- Embedding:  
  `https://apps.inside.anl.gov/argoapi/api/v1/resource/embed/`

API explore web interface (Swagger UI):  
`https://apps.inside.anl.gov/argoapi/docs`  
Test your API calls from your browser.

---

## What’s New!

### NEW! UPDATED - Ready for testing/feedback: Streaming endpoint

Now available for testing and use in the API apps-dev environment, we have a separate endpoint to return streaming responses through the Argo Gateway API:  

`https://apps-dev.inside.anl.gov/argoapi/api/v1/resource/streamchat/`

The streaming endpoint is now working for all OpenAI, Google, and Anthropic models. A Python testing script is available as a starting point here: `argoapi_streamchat_test.py`

```python
import httpx
import time

# API endpoint to POST
url = "https://apps-dev.inside.anl.gov/argoapi/api/v1/resource/streamchat/"

# Data to match the working cURL format

data = {
    "user": "<ENTER YOUR ANL DOMAIN USERNMAE>",
    "model": "gpt4o",
    # --> OPTION 1 - Send system/prompt fields:
    # "system": "You are a large language model with the name Argo.",
    # "prompt": ["Tell me something interesting about quantum mechanics."],
    # --> OPTION 2 - Send messages object field:
     "messages": [
         {"role": "system", "content": "You are a large language model with the name Argo"},
         {"role": "user","content": "Tell me something interesting about quantum mechanics."}
     ],
    "stop": [],
    "temperature": 0.1
}

# Headers for streaming
headers = {
    "Content-Type": "application/json",
    "Accept": "text/plain",
    "Cache-Control": "no-cache",
    "Accept-Encoding": "identity",  # Important: Disable gzip compression
}

# Use httpx to send the request with streaming enabled
# Retry loop to continue calling until success
attempt = 1
while True:
    try:
        with httpx.stream("POST", url, json=data, headers=headers, timeout=120.0) as response:
            if response.status_code == 200:
                print(f"Connected successfully (attempt {attempt})")
                print(f" Status Code: {response.status_code}")
                print("Streaming Response:")
                print("-" * 50)

                for chunk in response.iter_text():
                    if chunk:
                        print(chunk, end="", flush=True)
        
                print(f"\n{'-' * 50}")
                print(f"Stream completed.")
                break  # Exit the loop on success

            else:
                print(f"Attempt {attempt} failed (status {response.status_code}), retrying...")

    except httpx.TimeoutException:
        print("Request timed out")
    except Exception as e:
        print(f"Attempt {attempt} failed ({e}), retrying...")
    
    attempt += 1
    time.sleep(1)  # Brief pause between retries
```

Would you like me to also help you insert this at a specific place in your existing Markdown file or generate any additional explanation or headings?

Please note that the `httpx` library is used to enable streaming and the `requests` library does not support this feature. If you want to take a look at some interesting metadata of the streaming text returned from the LLMs, then you can use this testing script: `argoapi_streamchat_metadata_test.py`
Certainly! Below is the content of your Python script formatted as a Markdown code block. You can easily copy and paste this into your existing `.md` file without affecting other content:

```python
import httpx
import time

# API endpoint to POST
url = "https://apps-dev.inside.anl.gov/argoapi/api/v1/resource/streamchat/"

# Data to match the working cURL format

data = {
    "user": "<ENTER YOUR ANL DOMAIN USERNMAE>",
    "model": "gpt4o",
    # --> OPTION 1 - Send system/prompt fields:
    # "system": "You are a large language model with the name Argo.",
    # "prompt": ["Tell me something interesting about quantum mechanics."],
    # --> OPTION 2 - Send messages object field:
     "messages": [
         {"role": "system", "content": "You are a large language model with the name Argo"},
         {"role": "user","content": "Tell me something interesting about quantum mechanics."}
     ],
    "stop": [],
    "temperature": 0.1
}

# Headers for streaming
headers = {
    "Content-Type": "application/json",
    "Accept": "text/plain",
    "Cache-Control": "no-cache",
    "Accept-Encoding": "identity",  # Disable gzip compression
}

# Use httpx to send the request with streaming enabled
# Retry loop to continue calling until success
attempt = 1
while True:
    try:
        with httpx.stream("POST", url, json=data, headers=headers, timeout=120.0) as response:
            if response.status_code == 200:
                print(f"\nConnected successfully (attempt {attempt})")
                print(f" Status Code: {response.status_code}")
                print(f" Response Headers:\n {dict(response.headers)}")
                print("\nStreaming Response:")
                print("-" * 50)

                # Metadata collection
                chunk_count = 0
                total_chars = 0
                chunk_sizes = []
                chunk_times = []
                start_time = time.time()
                last_chunk_time = start_time
                first_chunk_time = None

                for chunk in response.iter_text():
                    if chunk:
                        current_time = time.time()
                        
                        # Record first chunk timing
                        if first_chunk_time is None:
                            first_chunk_time = current_time
                        
                        chunk_count += 1
                        chunk_size = len(chunk)
                        total_chars += chunk_size
                        chunk_sizes.append(chunk_size)
                        
                        # Time since last chunk
                        time_since_last = current_time - last_chunk_time
                        chunk_times.append(time_since_last)
                        last_chunk_time = current_time
                        
                        print(chunk, end="", flush=True)
        
                end_time = time.time()
                total_duration = end_time - start_time
                streaming_duration = end_time - (first_chunk_time or start_time)
                
                print(f"\n{'-' * 50}")
                print("ðŸ“Š STREAMING METADATA")
                print(f"Total chunks received: {chunk_count}")
                print(f"Total characters: {total_chars:,}")
                print(f"Total duration: {total_duration:.2f}s")
                print(f"Time to first chunk: {(first_chunk_time - start_time):.2f}s" if first_chunk_time else "N/A")
                print(f"Streaming duration: {streaming_duration:.2f}s")
                
                if chunk_count > 0:
                    avg_chunk_size = sum(chunk_sizes) / len(chunk_sizes)
                    min_chunk_size = min(chunk_sizes)
                    max_chunk_size = max(chunk_sizes)
                    
                    print(f"Average chunk size: {avg_chunk_size:.1f} chars")
                    print(f"Chunk size range: {min_chunk_size} - {max_chunk_size} chars")
                    print(f"Characters per second: {total_chars / streaming_duration:.1f}")
                    print(f"Chunks per second: {chunk_count / streaming_duration:.1f}")
                    
                    if len(chunk_times) > 1:  # Skip first chunk time (always 0)
                        avg_chunk_interval = sum(chunk_times[1:]) / len(chunk_times[1:])
                        min_interval = min(chunk_times[1:])
                        max_interval = max(chunk_times[1:])
                        print(f"Average time between chunks: {avg_chunk_interval:.3f}s")
                        print(f"Chunk interval range: {min_interval:.3f}s - {max_interval:.3f}s")
                
                break  # Exit the loop on success
            
            else:
                print(f"Attempt {attempt} failed (status {response.status_code}), retrying...")

    except httpx.TimeoutException:
        print("Request timed out")
    except Exception as e:
        print(f"Attempt {attempt} failed ({e}), retrying...")
    
    attempt += 1
    time.sleep(1)  # Brief pause between retries
```

Would you like me to help you insert it at a specific place or add any additional formatting?

Please test and provide feedback: A few more error handling needs to still be included and I welcome your feedback ASAP. As soon as we feel this endpoint is stable, then we can push it through to production. Post your testing results/experience in the Teams Argo API CoP or email mdearing@anl.gov. Thank you!

---

### NEW! More OpenAI models are here!

These latest models are available for use in the API apps-dev environment for testing (apps-dev).

Model IDs:  
`gpto3 | gpto4mini | gpt41 | gpt41mini | gpt41nano`

---

### NEW! Google Gemini and Anthropic Claude models are here!

These latest models are available for use in the API apps-dev environment for testing (apps-dev). There are many new features and opportunities to leverage with these models, which will have to be added in the near future. Initially, we have these accessible for text-only via the `/chat/` (non-streaming) endpoint. There are also some different configuration requirements and options compared to OpenAI models, so additional review is necessary to understand how to best interact with all models from across these multiple vendors.

Model IDs:  
`gemini25pro | gemini25flash | claudeopus4 | claudesonnet4 | claudesonnet37 | claudesonnet35v2`

---

### NEW! Want to Vibe Code with Argo?

Check out the new instructions documentation:  
 — please let Matthew Dearing know what you think and share any edits/suggestions. Thank you!

Continue, Cline, aider, Void IDE

- The o1 model is now available for use in the API apps-dev environment for testing (apps-dev). Please note that the prompting structure allows for separate “system” and “user” prompts. However, all o-series reasoning models do not accept “temperature” and “top_p” and require “max_completion_tokens” instead of “max_tokens”. (Read more)
- The latest snapshot of GPT-4o (“2024-11-20”) model is now available for use in the API apps-dev environment for testing (apps-dev). Please use the model name: `gpt4olatest`. And, no joke, this model likes to use emojis. :-)
- The o3-mini model is now available for use in the API apps-dev environment for testing (apps-dev). Please note that the prompting structure allows for separate “system” and “user” prompts. However, it does not accept “temperature” and “top_p” and requires “max_completion_tokens” instead of “max_tokens”.
- The o1-mini model is now available for use in the API apps-dev environment for testing (apps-dev). Please note that the prompting structure is similar to o1-preview, specifically in that the model does not accept the “system” prompt.

---

## Getting started and connected

Quick Starts are available below in the ‘Example & Code Template’ sections for the Chat Completion and Embedding endpoint.

**Recommendation:** If you do not have a local Python development environment already configured, then we recommend downloading and installing Postman (free for individual use) as the most straightforward way to test calling the Argo Gateway API. Or, you may use the Argo API test docs UI at:  
- DEV: `https://apps-dev.inside.anl.gov/argoapi/docs`  
- PROD: `https://apps.inside.anl.gov/argoapi/docs`

---

## Usage request (general users)

At this time, you are welcome to leverage the Argo Gateway API for your Argonne-focused LLM-as-a-service needs.

Because each call to Argo incurs a small cost per prompt and per response with GPT-3.5, GPT-4, GPT-4o, GPT o1-preview, and all text embedding models, we ask that any large or long-term, automated runs are first reviewed and coordinated with Matthew Dearing, mdearing@anl.gov, for awareness.

For large (and expensive) runs, we can work with you and your division to configure an existing funded project pay for any high-volume use of the GPT models through Argo. Please reach out to Matthew Dearing (mdearing@anl.gov) for more information. Your cooperation will help with transparency of early user while we continue to develop this service and help ensure funds are available to support your needs.

---

## Usage request (within CELS)

We have a separate collection of the same GPT LLMs for exclusive use by Argo users within CELS. If you are an Argo Gateway API user working on a CELS-funded project, then you now have the option to utilize the OpenAI models that are financially supported by CELS.

**Current process:**  
To use the CELS-funded models in your API calls, you first need to be included in a special user role that will enable your access. This role-based user feature allows you to set the “user” field to your ANL domain name or a service account to gain access the CELS-specific OpenAI models.

**Action:** If you are a user of the CELS Argo LLM models, then please email:  
- Craig Stacey (stace@anl.gov)  
- Anthony Avarca (aavarca@anl.gov)  
to be included in this role.

---

## Technical Questions

For technical questions, please contact Matthew Dearing (mdearing@anl.gov).

We have an Argo API CoP group on Teams — please let Matthew know if you would like to join this channel to contribute to the continued development and use cases of the Argo Gateway API. You will have notifications of the latest updates and direct access for questions and discussions related to the use of the Argo Gateway API.

---

## Enhancement Requests

To request an enhancement, please use Vector to ‘Make a Request’ and select the ‘Argonne Application Enhancement’ item. On the form, enter “Argo Gateway API Prod” as the Application Service Name.

---

## Special Networking Connection Needs

The machine or server making the API calls to Argo must be connected to Argonne internal network or through VPN on an Argonne-managed computer if you are working off-site.

If your internal Argonne machine does not have access to the `apps.inside.anl.gov` domain space, then a firewall conduit can be configured to enable access from your local IP address to the Argo Gateway API.

To request this firewall conduit, please submit a Vector ticket here:

- **Description:** “Need access to the Argo Gateway API endpoints.”  
- **Object Group Information:** Select "BIS_Argo_Access" from the drop-down menu  
- **Object-Group Additions:** Click [Add] button  
- **Pop-up window:** IP Address or Network: Enter IP address. Repeat the process to add more than one IP address.

---

## Feature Listing

- Exponential backoff is included to support concurrent response during high-volume use and alleviate bottlenecks if we experience token count limits by the LLM hosting service (Azure).
- Informative error handling for incorrect API calls details or structure.
- Two ways to prompt:  
  1. Pass the complete “messages” object  
  2. Individual “system” and “prompt” (user) fields  
- … (TODO: fill out this list)

---

## Coming soon

The current token count rate for cumulative incoming requests is set at 240,000 tokens per minute. This rate is dynamically increased as resources are available within the Azure instance that hosts the selected LLM. We expect to be able to request higher rates in the future — but this limit is what we have today.

To alleviate code crashes (or what appear to be timeouts) when this limit is reached during high volume API call routines, we will implement an exponential backoff process that will briefly pause your next request until the one-minute timing is reset. This will eliminate the need for users to manage this server error responses and should allow for fairness in the pausing of requests when multiple users are calling the API simultaneously.

---

## Argo Community Developer Code Share

We have a DOE-hosted GitLab repository (offered through DOE CODE) to curate our Argonne community development of Argo-related codes and tools, such as a proxy to make Argo compatible with OpenAI calls. This repository is public so anyone here can clone tools for use within your Argonne-related work.

Repository URL:  
`https://gitlab.osti.gov/ai-at-argonne`

If you are interested in contributing your code (everyone is welcome!), please email Matthew Dearing (mdearing@anl.gov). A quick registration process required with DOE CODE to give you contributor access, and then we will set up a new project for you to push your code. Detailed instructions for this process are available there.

---

## Endpoint: Chat Completion

POST to (PROD environment)  
`https://apps.inside.anl.gov/argoapi/api/v1/resource/chat/`

or POST to (TEST environment)  
`https://apps-test.inside.anl.gov/argoapi/api/v1/resource/chat/`

or POST to (DEV environment)  
`https://apps-dev.inside.anl.gov/argoapi/api/v1/resource/chat/`

---

### Structure of the API Call Object

Required: Please include your personal Argonne domain account user name or a service account in the “user” field. This value is logged so we can track usage at the Division level. If you created a service account to represent calls from an application, then this name may be included in the “user” field instead.

#### Option 1: Messages Object

Sample Python script: `[ argoapi_chat_messages_test.py ]`

```json
{
  "user": "<your ANL domain user, e.g., mdearing>",
  "model": "<required, input a valid name>",
  "messages": [
    {"role": "system",
      "content": "You are a large language model with the name Argo"},
    {"role": "user",
      "content": "What is your name?"},
    {"role": "assistant",
      "content": "My name is Argo."},
    {"role": "user", 
      "content": "What are you?"}
  ],
  "stop": [],
  "temperature": 0.1,
  "top_p": 0.9
}
```

*Important for o1-preview and o1-mini:*  
This LLM model only accepts the `{“role”: “user”, “content”: “<your prompt>”}` dictionary in the messages object. The “system”, “temperature”, “top_p”, and “max_tokens” field values will be ignored.

---

#### Option 2: Singular System + prompt

Sample Python script: `[ argoapi_chat_test.py ]`

```json
{
  "user": "<your ANL domain user, e.g., mdearing>",
  "model": "<required, input a valid name>",
  "system": "<NULL, or e.g., You are a large language model with the name Argo",
  "prompt": ["what is your name?"],
  "stop": [],
  "temperature": 0.1,
  "top_p": 0.9,
  "max_tokens": 1000,
  "max_completion_tokens": 1000
}
```

*Important for o1-preview and o1-mini:*  
This LLM model only accepts the `"prompt": ["<your prompt>"]` field. The “system”, “temperature”, “top_p”, and “max_tokens” field values will be ignored.

---

## Valid LLM Model Names

The “model” field must include one of the following strings (to replace `<required, input a selection>` in the same calls above):

### OpenAI

| Model ID       | Description                          | Max Token Input | Max Token Output | Training Data        | Notes                                                                                  |
|----------------|----------------------------------|-----------------|------------------|----------------------|----------------------------------------------------------------------------------------|
| gpt35          | GPT-3.5 Turbo                    | 4,096           | -                | Up to Sept 2021      |                                                                                        |
| gpt35large     | GPT-3.5 Turbo 16k               | 16,384          | -                | Up to Sept 2021      |                                                                                        |
| gpt4large      | GPT-4                           | 8,192           | -                | Up to Sept 2021      |                                                                                        |
| gpt4turbo      | GPT-4 Turbo                     | 128,000         | 4,096            | Up to Dec 2023       | Responds slower than GPT-3.5                                                          |
| gpt4o          | GPT-4o “2024-08-06”             | 128,000         | 16,384           | Up to Oct 2023       | Text-based interactions only                                                          |
| gpt4olatest    | GPT-4o “2024-11-20”             | 128,000         | 16,384           | Up to Oct 2023       | Text-based interactions only; only in dev                                             |
| gpto1preview   | GPT o1-preview (retiring July 27, 2025) | 128,000         | 32,768           | Up to Oct 2023       | Tools/function calling not supported; only user prompt and max_completion_tokens used  |
| gpto1mini      | GPT o1-mini                     | 128,000         | 65,536           | Up to Oct 2023       | Similar notes as o1-preview                                                           |
| gpto3mini      | GPT o3-mini                    | 200,000         | 100,000          | Not specified        | Does not accept temperature/top_p/max_tokens; accepts max_completion_tokens; streaming available |
| gpto1          | GPT o1                         | 200,000         | 100,000          | Not specified        | Same restrictions as above; streaming not available                                   |
| gpto3          | GPT o3                         | -               | -                | -                    | Does not accept temperature/top_p/max_tokens; accepts max_completion_tokens           |
| gpto4mini      | GPT o4-mini                    | -               | -                | -                    | Same as above                                                                         |
| gpt41          | GPT 41                        | 1,000,000       | 16,384           | -                    | Accepts temperature/top_p/max_tokens and max_completion_tokens                        |
| gpt41mini      | GPT 41 mini                   | 1,000,000       | 16,384           | -                    | Same as above                                                                         |
| gpt41nano      | GPT 41 nano                   | 1,000,000       | 16,384           | -                    | Same as above                                                                         |

---

### Google

| Model ID      | Description              | Max Token Input | Max Token Output | Notes                                                                                 |
|---------------|--------------------------|-----------------|------------------|---------------------------------------------------------------------------------------|
| gemini25pro   | Google Gemini Pro 2.5    | 1,048,576       | 65,536           | Text-only model; Argo max_tokens maps to Gemini max_output_tokens                     |
| gemini25flash | Google Gemini 2.5 Flash  | 1,048,576       | 64,536           | Text-only model; thinking features planned; Flash-Lite version not CUI-compliant yet  |

More details: https://ai.google.dev/gemini-api/docs/models#gemini-2.5-pro

---

### Anthropic

| Model ID          | Description           | Max Token Input | Max Token Output | Notes                                                                                      |
|-------------------|-----------------------|-----------------|------------------|--------------------------------------------------------------------------------------------|
| claudeopus4       | Anthropic Claude Opus 4 | 200,000         | 32,000           | Text-only; requires max_tokens, temperature, top_p; defaults provided if missing          |
| claudesonnet4     | Anthropic Claude Sonnet 4 | 200,000         | 64,000           | Same as above                                                                             |
| claudesonnet37    | Anthropic Sonnet 3.7    | 200,000         | 128,000          | Same as above                                                                             |
| claudesonnet35v2  | Anthropic Sonnet 3.5 v2 | 200,000         | 8,000            | Same as above                                                                             |

Note: More than 21,000 output tokens require streaming mode.

---

## Additional Fields

| Field               | Default | Type             | Optional | Description                                                                                              | Notes                                  |
|---------------------|---------|------------------|----------|----------------------------------------------------------------------------------------------------------|----------------------------------------|
| stop                | null    | String or array  | Yes      | Up to four sequences where the API will stop generating further tokens. Returned text won't contain stop sequence. | Not available for GPT o1-preview model |
| temperature         | null    | number          | Yes      | Sampling temperature between 0 and 2. Higher means more risk-taking. Try 0.9 for creativity, 0 for deterministic answers. | Not available for GPT o1-preview model |
| top_p               | null    | number          | Yes      | Nucleus sampling alternative to temperature. E.g., 0.1 means top 10% probability mass tokens considered. | Not available for GPT o1-preview model |
| max_tokens          | null    | integer         | Yes      | Maximum tokens to generate in completion. Prompt + max_tokens can't exceed context length.               | Not available for GPT o1-preview model |
| max_completion_tokens | null  | integer         | Yes      | Only available for GPT o1-preview model.                                                                |                                        |

---

## Example & Code Template

Example Python scripts: `[ argoapi_chat_test.py ]` and `[ argoapi_chat_messages_test.py ]`

Example using the Postman API platform (using system + prompt fields):

Example using the Postman API platform (messages field):

---

## Endpoint: Embeddings

POST to (PROD environment)  
`https://apps.inside.anl.gov/argoapi/api/v1/resource/embed/`

or POST to (TEST environment)  
`https://apps-test.inside.anl.gov/argoapi/api/v1/resource/embed/`

or POST to (DEV environment)  
`https://apps-dev.inside.anl.gov/argoapi/api/v1/resource/embed/`

---

### Structure of the API Call Object

Required: Please include your personal Argonne domain account user name or a service account in the “user” field. This value is logged so we can track usage at the Division level. If you created a service account to represent calls from an application, then this name may be included in the “user” field instead.

```json
{
  "user": "<your ANL domain user, e.g., mdearing>",
  "model": "<required, input a valid name>",
  "prompt": [
    "string_one",
    "string_two",
    "string_three"
  ]
}
```

---

### Valid LLM Model Names for Embeddings

Three text embedding models are available for all users:

| Model ID | Description                 | Max Input Tokens | Output Dimension |
|----------|-----------------------------|------------------|------------------|
| ada002   | text-embedding-ada-002      | 8,191            | 1,536            |
| v3large  | text-embedding-3-large      | 8,191            | 3,072            |
| v3small  | text-embedding-3-small      | 8,191            | 1,536            |

Maximum number of elements in the prompt list: 16 – the return object will include a separate embedding as a 1D array/list for each string in the prompt list.

---

### Example & Code Template

Example Python script: `[ argoapi_embedding_test.py ]`

Example using the Postman API platform:

---

If you want me to prepare this as a downloadable file content or help with anything else, just let me know!