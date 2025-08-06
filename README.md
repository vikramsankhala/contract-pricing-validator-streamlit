# Contract Pricing Validator - Streamlit Application

A Python Streamlit application for validating contract pricing using SAP AI Core. This application allows users to upload contract files, compare them, and identify discrepancies using AI-powered analysis through SAP's enterprise AI platform.

## Features

- 📊 **Dashboard**: Overview of contracts, validations, and metrics
- 📤 **Contract Upload**: Support for CSV, Excel, and JSON files
- 📋 **Contract Management**: View and manage uploaded contracts
- 🔍 **AI-Powered Validation**: Compare contracts using SAP AI Core
- 📊 **Results Analysis**: Detailed discrepancy and insight reports
- 📈 **Reporting**: Export data and generate analytics
- 🐳 **Docker Support**: Easy deployment with Docker

## Prerequisites

- Python 3.11 or higher
- SAP AI Core access and credentials
- Docker (optional, for containerized deployment)

## Installation

### Local Development

1. **Clone or download the application files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   ```bash
   cp env.example .env
   ```
   Edit `.env` file and add your SAP AI Core credentials:
   ```
   SAP_AI_CORE_URL=https://your-sap-ai-core-instance.com
   SAP_AI_CORE_TOKEN=your-sap-ai-core-token
   SAP_AI_CORE_RESOURCE_GROUP=your-resource-group
   SAP_AI_CORE_DEPLOYMENT_ID=your-deployment-id
   ```

4. **Run the application**:
   ```bash
   streamlit run app.py
   ```

5. **Access the application**:
   Open your browser and go to `http://localhost:8501`

### Docker Deployment

1. **Build the Docker image**:
   ```bash
   docker build -t contract-pricing-validator .
   ```

2. **Run the container**:
   ```bash
   docker run -p 8501:8501 \
     -e SAP_AI_CORE_URL=your-url \
     -e SAP_AI_CORE_TOKEN=your-token \
     -e SAP_AI_CORE_RESOURCE_GROUP=your-group \
     -e SAP_AI_CORE_DEPLOYMENT_ID=your-deployment \
     contract-pricing-validator
   ```

3. **Access the application**:
   Open your browser and go to `http://localhost:8501`

## Usage

### 1. Dashboard
- View overall metrics and statistics
- Monitor recent activity
- Check validation status distribution

### 2. Upload Contracts
- Provide contract name and ID
- Select source (QT, ECS_PQA, Other)
- Upload CSV, Excel, or JSON files
- View uploaded contract details

### 3. View Contracts
- Browse all uploaded contracts
- View contract details and items
- Check contract status and metadata

### 4. Run Validation
- Select two contracts to compare
- Run AI-powered validation using SAP AI Core
- View discrepancies and insights
- Check confidence scores

### 5. View Results
- Browse all validation results
- View detailed discrepancy reports
- Analyze insights and recommendations

### 6. Reports
- Export data to CSV format
- Generate analytics charts
- View discrepancy analysis

## File Formats Supported

- **CSV**: Comma-separated values
- **Excel**: .xlsx and .xls files
- **JSON**: JavaScript Object Notation

## SAP AI Core Integration

The application integrates with SAP AI Core for:
- Semantic contract analysis
- Discrepancy detection
- Insight generation
- Confidence scoring

### SAP AI Core Setup

1. **Access SAP AI Core**: Ensure you have access to SAP AI Core instance
2. **Create Resource Group**: Set up a resource group for your AI workloads
3. **Deploy Model**: Deploy a language model (e.g., GPT-4, Claude, or custom model)
4. **Get Credentials**: Obtain the necessary URL, token, and deployment ID
5. **Configure Environment**: Update the `.env` file with your credentials

### Configuration Parameters

| Parameter | Description | Required |
|-----------|-------------|----------|
| `SAP_AI_CORE_URL` | Your SAP AI Core instance URL | Yes |
| `SAP_AI_CORE_TOKEN` | Authentication token | Yes |
| `SAP_AI_CORE_RESOURCE_GROUP` | Resource group name | Yes |
| `SAP_AI_CORE_DEPLOYMENT_ID` | Model deployment ID | Yes |

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SAP_AI_CORE_URL` | SAP AI Core instance URL | Required |
| `SAP_AI_CORE_TOKEN` | Authentication token | Required |
| `SAP_AI_CORE_RESOURCE_GROUP` | Resource group | Required |
| `SAP_AI_CORE_DEPLOYMENT_ID` | Deployment ID | Required |
| `STREAMLIT_SERVER_PORT` | Streamlit server port | 8501 |
| `STREAMLIT_SERVER_ADDRESS` | Streamlit server address | 0.0.0.0 |
| `DEBUG` | Debug mode | False |

### Customization

You can customize the application by:
- Modifying the LLM prompts in `validator.py`
- Adding new file format support
- Extending the validation logic
- Customizing the UI components
- Integrating with additional SAP services

## Architecture

```
streamlit-app/
├── app.py              # Main application entry point
├── validator.py        # Core validation logic with SAP AI Core
├── ui_components.py    # UI components and pages
├── requirements.txt    # Python dependencies
├── Dockerfile         # Docker configuration
├── env.example        # Environment variables template
└── README.md          # This file
```

## Troubleshooting

### Common Issues

1. **SAP AI Core Connection Error**: Ensure your credentials are correct and the service is accessible
2. **Authentication Error**: Verify your token is valid and has proper permissions
3. **Deployment Error**: Check that the deployment ID exists and is active
4. **File Upload Error**: Check file format and size (max 50MB)
5. **Port Already in Use**: Change the port in environment variables
6. **Docker Build Error**: Ensure Docker is running and you have sufficient disk space

### Logs

- Streamlit logs are displayed in the terminal
- Check the browser console for client-side errors
- Docker logs: `docker logs <container-id>`

## Security Considerations

- Keep your SAP AI Core credentials secure
- Don't commit `.env` files to version control
- Use HTTPS in production
- Implement proper authentication if needed
- Follow SAP security best practices

## Performance

- File upload limit: 50MB
- Supported concurrent users: Depends on server resources
- SAP AI Core response time: Varies based on model and contract complexity
- Fallback mode available when SAP AI Core is unavailable

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions:
- Check the troubleshooting section
- Review the code comments
- Create an issue in the repository
- Consult SAP AI Core documentation

## Changelog

### Version 1.1.0
- Migrated from OpenAI to SAP AI Core
- Added fallback mode for testing
- Enhanced error handling
- Updated documentation

### Version 1.0.0
- Initial release
- Basic contract validation functionality
- Streamlit UI
- Docker support 