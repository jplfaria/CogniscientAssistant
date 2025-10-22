// Argo Gateway clients for BAML
// This file provides two approaches to connect to Argo

// Approach 1: Using the fixed argo-proxy (official tool with bug fix)
client<llm> ArgoProxyFixed {
  provider openai-generic
  options {
    base_url "http://localhost:8000/v1"
    model "gpt4o"
    api_key ""
    headers {
      "x-argo-user" env.ARGO_USER
    }
  }
}

// Approach 2: Using our custom proxy (CONCORDIA-style)
client<llm> ArgoCustomProxy {
  provider openai-generic
  options {
    base_url "http://localhost:8000/v1"
    model "gpt4o"
    api_key ""
  }
}

// Default Argo client (points to whichever is configured)
client<llm> ArgoDefault {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model env.DEFAULT_MODEL
    api_key ""
  }
}

// Model-specific clients for testing
// GPT-5 series (latest flagship)
client<llm> ArgoGPT5 {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "gpt5"
    api_key ""
  }
}

client<llm> ArgoGPT5Mini {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "gpt5mini"
    api_key ""
  }
}

// GPT-4.1 series (large context)
client<llm> ArgoGPT41 {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "gpt41"
    api_key ""
  }
}

// GPT-o series (reasoning)
client<llm> ArgoGPTo3 {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "gpto3"
    api_key ""
  }
}

// GPT-4 series
client<llm> ArgoGPT4 {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "gpt4o"
    api_key ""
  }
}

// Claude latest models
client<llm> ArgoClaudeOpus41 {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "claudeopus41"
    api_key ""
  }
}

client<llm> ArgoClaudeSonnet45 {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "claudesonnet45"
    api_key ""
  }
}

client<llm> ArgoClaudeHaiku45 {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "claudehaiku45"
    api_key ""
  }
}

// Claude older models (for compatibility)
client<llm> ArgoClaude {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "claudeopus4"
    api_key ""
  }
}

// Gemini models
client<llm> ArgoGemini {
  provider openai-generic
  options {
    base_url env.ARGO_PROXY_URL
    model "gemini25pro"
    api_key ""
  }
}