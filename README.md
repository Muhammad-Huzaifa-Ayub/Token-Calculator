# Token-Calculator
It calculates no. of tokens for LLMs like GPT, GEMINI, CLAUDE , etc .

Why I made it:

 > Token limits and costs matter when you scale AI usage.

 > Small inefficiencies add up — tracking tokens helps design concise prompts and sensible pipelines.

 > Useful for students, researchers, and anyone experimenting with LLMs.

What it does:

 > Counts tokens in any chat transcript using tiktoken (supports OpenAI-style encodings).

 > Easy CLI: python token_counter.py --file chat.txt --model gpt-4

 > Safe fallback handling for unrecognized model names and useful previews for sanity checks.

Why it helps you:

 > Know how long your prompts/contexts are — avoid truncation surprises.

 > Tune prompts to be more efficient and cost-effective.

 > Add this as a pre-step in pipelines to alert when token budgets are exceeded.

System requirements:

 > Python 3.8+

 > pip install tiktoken
