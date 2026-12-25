# Lab 20: Document assistant app (Release 2)
**Goal:** upload PDFs, ask a question, and see the answer with its sources.

## First half: guided (50 min)
1. Start Ollama and run `streamlit run app.py`. Upload the five policy PDFs.
2. Ask "Can I carry casual leave forward?" Open the source and check it.
3. Ask "What is the dress code?" A good assistant says it could not find it.
4. Find where the numbers like [1] are matched with the sources.

## Your turn
1. Show the search score beside each source.
2. Keep a history of questions and answers with `st.session_state`.

## Second half: your team (50 min)
1. Replace the policies with your own public documents.
2. Run your 30 questions. Record correct, wrong and "could not find" in a table.
3. Fix the most common failure, then test all 30 again.
4. Put Release 2 online with your key in Streamlit secrets.

## Show your teacher (Release 2)
- [ ] The public link
- [ ] The 30-question table, before and after your fix
