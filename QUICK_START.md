# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Python 3.11 or higher
- SAP AI Core access and credentials

### Option 1: Using Quick Start Scripts

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
chmod +x run.sh
./run.sh
```

### Option 2: Manual Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment:**
   ```bash
   cp env.example .env
   # Edit .env and add your SAP AI Core credentials
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser:**
   Go to `http://localhost:8501`

### Option 3: Docker

1. **Build and run:**
   ```bash
   docker-compose up --build
   ```

2. **Or using Docker directly:**
   ```bash
   docker build -t contract-validator .
   docker run -p 8501:8501 \
     -e SAP_AI_CORE_URL=your-url \
     -e SAP_AI_CORE_TOKEN=your-token \
     -e SAP_AI_CORE_RESOURCE_GROUP=your-group \
     -e SAP_AI_CORE_DEPLOYMENT_ID=your-deployment \
     contract-validator
   ```

## 📋 First Steps

1. **Upload Sample Data:**
   - Go to "Upload Contracts"
   - Upload `sample_data/contract_a.csv` as "Contract A"
   - Upload `sample_data/contract_b.csv` as "Contract B"

2. **Run Validation:**
   - Go to "Run Validation"
   - Select both contracts
   - Click "Run Validation"

3. **View Results:**
   - Check "View Results" for detailed analysis
   - Explore "Reports" for analytics

## 🔧 Configuration

Edit `.env` file:
```
SAP_AI_CORE_URL=https://your-sap-ai-core-instance.com
SAP_AI_CORE_TOKEN=your-sap-ai-core-token
SAP_AI_CORE_RESOURCE_GROUP=your-resource-group
SAP_AI_CORE_DEPLOYMENT_ID=your-deployment-id
STREAMLIT_SERVER_PORT=8501
DEBUG=False
```

## 📁 File Structure

```
streamlit-app/
├── app.py              # Main application
├── validator.py        # Core logic with SAP AI Core
├── ui_components.py    # UI pages
├── requirements.txt    # Dependencies
├── Dockerfile         # Docker config
├── docker-compose.yml # Docker compose
├── run.sh             # Linux/Mac script
├── run.bat            # Windows script
├── sample_data/       # Test data
└── README.md          # Full documentation
```

## 🆘 Need Help?

- Check the full [README.md](README.md)
- Review troubleshooting section
- Ensure your SAP AI Core credentials are valid
- Consult SAP AI Core documentation 