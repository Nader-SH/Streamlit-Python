## Streamlit Dashboard

This project is a multi-page Streamlit application for exploring and reporting on product data. It pulls live product information from the Fake Store API (configurable via `.env`) and visualizes metrics with Matplotlib-based charts. Users can filter data, inspect products (including thumbnails), and export filtered results to Excel or PDF.

### Features
- Live data fetch from Fake Store API or local CSV sample.
- Interactive sidebar filters (date range, numeric columns).
- Line and bar charts rendered with Matplotlib.
- Raw data preview with inline product images.
- Report exports: Excel (via `pandas`) and PDF (via `reportlab`).
- Dark theme customization via `.streamlit/config.toml`.

### Project Structure
- `app.py`: Simple landing page loading sample data.
- `pages/dashboard.py`: Main dashboard page with filters and charts.
- `pages/reports.py`: Download page for Excel/PDF exports.
- `components/`: Reusable UI pieces (charts, filters).
- `utils/`: Helpers for data loading, API fetch, report generation.
- `assets/`: Static assets (e.g., `logo.png`).
- `.streamlit/config.toml`: Theme configuration.
- `requirements.txt`: Python dependencies.

### Prerequisites
- Python 3.10+
- pip (or another package manager)

### Setup
1. **Clone or download** this repository.
2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   # source venv/bin/activate # macOS/Linux
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure environment variables** (optional but recommended):
   - Copy `.env.example` to `.env` (create manually if missing).
   - Set values such as:
     ```
     FAKE_STORE_API_URL=https://fakestoreapi.com
     ```

### Running the App
```bash
streamlit run app.py
```
Streamlit will open the default browser showing the dashboard landing page. Navigate through the sidebar to switch pages (`Dashboard`, `Reports`, etc.).

### Usage Notes
- If the Fake Store API is unavailable, use the "Use demo sample data" button on the dashboard.
- Upload your own CSV (with optional `date` column) via Streamlit’s file uploader to replace sample data.
- The reports page relies on the filtered dataset from the dashboard; ensure filters are applied before exporting.

### Development Tips
- Cached functions (`@st.cache_data`) reduce repeated API calls and repeated CSV reads.
- Modify `.streamlit/config.toml` to tweak the app theme.
- Static assets (like `assets/logo.png`) can be referenced in Streamlit components if desired.

### Troubleshooting
- **Duplicate widget keys**: Ensure each Streamlit widget has a unique `key` when reused.
- **Missing images in data table**: Columns named `image`, `image_url`, `thumbnail`, etc., are auto-rendered as thumbnails.
- **API errors**: Verify `FAKE_STORE_API_URL` is set and reachable; the app falls back to default sample data when the fetch fails.

### License
Provide your chosen license here (e.g., MIT). Replace this section or remove it if not applicable.

