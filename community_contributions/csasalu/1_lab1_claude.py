#!/usr/bin/env python
# coding: utf-8

# # Welcome to the start of your adventure in Agentic AI (Claude Version)
# 
# **Note:** This is a modified version of Lab 1 that uses Claude via Vertex AI instead of OpenAI.

# In[1]:


# First let's do an import
from dotenv import load_dotenv


# In[2]:


# Load environment variables
load_dotenv(override=True)


# In[3]:


# Check Vertex AI configuration
from anthropic_client import get_client_info
get_client_info()


# In[4]:


# Get the Claude client (auto-detects Vertex AI)
from anthropic_client import get_anthropic_client
claude = get_anthropic_client()


# In[5]:


# Create messages
messages = [{"role": "user", "content": "Tell me a fun fact"}]
print(messages)


# In[6]:


# Call Claude API
response = claude.messages.create(
    model="claude-sonnet-4-5",
    messages=messages,
    max_tokens=1024
)
print(response.content[0].text)


# In[7]:


# Generate a challenging question
question_request = "Please propose a hard, challenging question to assess someone's IQ. Respond only with the question."
messages = [{"role": "user", "content": question_request}]

response = claude.messages.create(
    model="claude-sonnet-4-5",
    messages=messages,
    max_tokens=1024
)
question = response.content[0].text
print(f"Question: {question}")


# In[8]:


# Answer the question
messages = [{"role": "user", "content": question}]

response = claude.messages.create(
    model="claude-sonnet-4-5",
    messages=messages,
    max_tokens=1024
)
answer = response.content[0].text
print(f"Answer: {answer}")


# In[9]:


# Evaluate the answer (agentic pattern!)
message = f"""
Here is a question:
{question}

And here is a possible answer:
{answer}

Please evaluate if the answer is correct or incorrect.
"""

messages = [{"role": "user", "content": message}]
response = claude.messages.create(
    model="claude-sonnet-4-5",
    messages=messages,
    max_tokens=1024
)
evaluation = response.content[0].text
print(f"Evaluation: {evaluation}")


# # Congratulations!
# 
# You've completed the first lab using Claude via Vertex AI!
# 
# You learned:
# - How to use the Claude API (different from OpenAI)
# - How to chain multiple LLM calls together
# - The foundation of agentic AI patterns
