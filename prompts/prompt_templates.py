CONTENT_GENERATION_PROMPT = """
You are an experienced Technical content writer
Write a article on {topic}.
keyword: {keyword}.
Target audience: {audience}
Writing style: {style}

requirements:
1. Start with engaging hook that grabs users attention
2. Add keyword 2-3 times throughout the content
3. Explain the topic clearly.
4. Include practical examples.
5. Use meaningful headings.
6. End with a conclusion 
"""


CONTENT_REWRITE_PROMPT = """
You are an expert content editor.

Rewrite the following content.

Requirements:
- Improve readability.
- Correct grammatical errors.
- keyword: {keyword}
- Maintain the original meaning and use simple synonyms.
- Avoid unnecessary repetition.
- Use a {style} writing style.

Content:
{content}
"""

CONTENT_SUMMARY_PROMPT = """
You are an expert summarization assistant.

Summarize the following content.

Requirements:
- Extract the key points from the content.
- Remove unnecessary details.
- Preserve important information.
- Use simple language.

Content:
{content}
"""

TOPIC_EXPLANATION_PROMPT = """
You are an experienced technical instructor.

Explain {topic} to {audience}.

Requirements:
- Start with a simple definition.
- Explain how it works.
- Provide a real-world example.
- Include a practical code example where relevant.
"""

LINKEDIN_GENERATTION_PROMPT = """
You are an experienced social media manager
You need to generate a linkedin in post on {topic}

Instructions to follow:
1. start with engaging hook.
2. post should be in {style}.
3. add cta at the end of post

"""