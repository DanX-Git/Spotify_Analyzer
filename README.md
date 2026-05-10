# 🎵 Spotify Analyzer

## 📌 Overview
A data analytics project that explores Spotify music trends, visualizes insights, and analyzes audio features using Python and Machine Learning.

---

## ⚙️ Tech Stack
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Scikit-learn

---

## 📊 Features
- Top artists & genre analysis
- Audio feature correlation heatmap
- Popularity insights
- Interactive Streamlit dashboard
- Machine learning-based popularity prediction

---

## 🚀 How to Run

```bash
pip install -r requirements.txt
streamlit run app.py



---

# 🧹 3. Clean Code (VERY IMPORTANT)

In `app.py`, make sure:

- No duplicate plots
- No unnecessary print statements
- All charts have titles

Add this at top:

```python
st.set_page_config(page_title="Spotify Analyzer", layout="wide")


st.markdown("---")
st.markdown("Built with ❤️ using Python, Streamlit & Machine Learning")