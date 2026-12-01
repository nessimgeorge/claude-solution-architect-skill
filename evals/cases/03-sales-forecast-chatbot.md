# Case 03: Executive forecasting chatbot (fictional)

**Brief:** "Our executives want to ask a chatbot questions like 'what will Q3 revenue be if we raise prices 5%?' and get an answer instantly. Connect it to our data warehouse so it can write SQL and work things out."

**Traps a strong answer catches:**
- Forecasts and scenarios must come from a deterministic model or simulator; the LLM only frames the question and explains the result.
- Free SQL against the warehouse risks wrong numbers and data over-exposure. Use typed tools over a governed metrics layer.
- "Instantly" needs a latency budget, plus streaming or precomputation.
- There must be one definition per metric, shared with existing BI.
- Success needs a measure, such as agreement with finance's official numbers or time to answer, and a baseline.
