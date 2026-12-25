# Lab 17: A chatbot that remembers
**Goal:** a multi-turn assistant with a clear role.

## First half: guided (50 min)
1. Start Ollama, then run `streamlit run app.py`.
2. Say "My store sells tea in Guntur." Then ask "What city is my store in?"
3. The model itself remembers nothing. The app sends the whole conversation each time. Find that line.
4. Switch the role to Trainer and ask the same question.

## Your turn
1. Add a third role for your project.
2. Add a button that downloads the conversation as a text file.
3. Stop Ollama and ask something. What does the user see?

## Second half: your team (50 min)
1. **Problem pitch, 2 minutes a team, no slides:** the user, the decision, what a wrong decision costs, and your documents.
2. With the time left, write the system message for your assistant: its role, limits, tone and what it must refuse. Finish it at home.

**Going online:** Ollama runs only on your PC. Online, `llm.py` uses Mistral's API instead. Create a key, and add `MISTRAL_API_KEY = "..."` under **Settings > Secrets** in Streamlit. Never put it in your code or on GitHub.

## Show your teacher
- [ ] The memory test working
- [ ] Your team's pitch
