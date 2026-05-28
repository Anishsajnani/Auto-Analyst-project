# ⚡ AutoAnalyst AI

> AI-powered data intelligence dashboard for D2C & e-commerce brands.  
> Upload any CSV or Excel file → get instant KPIs, AI narrative insights, and a real conversational Q&A.

**Live Demo →** [your-app.streamlit.app](#)

---

## Features

| Feature | Description |
|---|---|
| 📂 CSV + Excel support | Upload `.csv`, `.xlsx`, or `.xls` |
| 🚀 Auto KPI Detection | Order value, return rate, delivery time, ratings |
| ⚡ Business Health Score | Scored 0–100 with root-cause explanations |
| 🧠 AI Narrative Insights | explains *why* each metric matters |
| 💬 Real AI Q&A | Multi-turn chat — ask anything |
| 📊 Visual Analytics | Distribution, category, return-rate, channel charts |
| 📥 Export | Download cleaned data as CSV |

---

## Tech Stack

- **Frontend:** Streamlit
- **Data:** Pandas, Matplotlib, Seaborn, OpenPyXL
- **AI:** Anthropic Claude
- **Deployment:** Streamlit Community Cloud (free)

---

## Project Structure

```
autoanalyst-ai/
├── app.py               # Main Streamlit application
├── generate_data.py     # Script to generate sample D2C dataset
├── d2c_dataset.csv      # Sample dataset (1000 orders)
├── requirements.txt     # Python dependencies
└── .streamlit/
    └── secrets.toml     # API keys (DO NOT commit)
```

---

Built by **Anish** | AutoAnalyst AI
