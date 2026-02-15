import streamlit as st
import requests
import time
import pandas as pd

st.set_page_config(page_title="GenAI SQL Chat", layout="wide")

st.title("GenAI SQL Chat")

question = st.text_input("Ask your database")

if st.button("Run Query") and question:

    progress = st.progress(0)
    status = st.empty()

    try:
        # -------- Progress Animation --------
        status.text("Understanding question...")
        progress.progress(25)
        time.sleep(0.3)

        status.text("Generating SQL...")
        progress.progress(50)
        time.sleep(0.3)

        status.text("Querying database...")
        progress.progress(75)

        # -------- Call Backend --------
        res = requests.post(
            "http://127.0.0.1:8000/ask",
            json={"question": question},
            timeout=60
        )

        data = res.json()

        status.text("Done")
        progress.progress(100)
        time.sleep(0.3)

        status.empty()
        progress.empty()

        # -------- Error Handling --------
        if "error" in data:
            st.error(data["error"])

            if "sql_attempted" in data:
                st.subheader("Blocked / Attempted SQL")
                st.code(data["sql_attempted"], language="sql")

        # -------- Success --------
        else:
            st.subheader("Generated SQL")
            st.code(data.get("sql", ""), language="sql")

            st.subheader("Database Result")

            result = data.get("result", [])

            try:
                # No rows
                if not result:
                    df = pd.DataFrame({"Result": ["No rows returned"]})

                # List of rows
                elif isinstance(result, list):

                    rows = []
                    for row in result:
                        if isinstance(row, (list, tuple)):
                            rows.append(list(row))
                        else:
                            rows.append([row])

                    df = pd.DataFrame(rows)

                    # Column naming
                    if df.shape[1] == 1:
                        df.columns = ["Result"]
                    else:
                        df.columns = [f"Column {i+1}" for i in range(df.shape[1])]

                    # Prevent dtype crash
                    df = df.astype(str)

                # Single value
                else:
                    df = pd.DataFrame({"Result": [str(result)]})

            except Exception:
                df = pd.DataFrame({"Result": ["Failed to render result"]})

            st.dataframe(df, width="stretch")

            # -------- CSV Download --------
            csv = df.to_csv(index=False)

            st.download_button(
                label="Download CSV",
                data=csv,
                file_name="query_results.csv",
                mime="text/csv"
            )

    except Exception as e:
        st.error(f"App error: {e}")
