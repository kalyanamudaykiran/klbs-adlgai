# Lab 23: Caching and speed
**Goal:** stop your app from repeating slow work.

## First half: guided (50 min)
1. Run `streamlit run app.py`. Move the slider with caching off, then on.
2. The first cached run is still slow. Why?
3. Learn the difference:
   - `st.cache_data` for **results**: tables, answers, numbers
   - `st.cache_resource` for **shared objects**: models, search indexes, connections

## Your turn
1. Change `ttl=600` to `ttl=5`. Wait and rerun. When would a short time limit matter to a business?
2. Decide: should today's stock price be cached for a day?

## Second half: your team (50 min)
1. Time each slow step in your app with `time.perf_counter()`.
2. Cache the two slowest steps and record the time before and after.
3. Never cache one user's private data with `st.cache_resource`, because all users share it.

## Show your teacher
- [ ] Your before and after times
