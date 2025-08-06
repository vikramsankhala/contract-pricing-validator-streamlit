# SAP AI Core Setup Guide

This guide will help you set up SAP AI Core integration for the Contract Pricing Validator application.

## Prerequisites

- Access to SAP AI Core instance
- SAP BTP (Business Technology Platform) account
- Appropriate permissions to create resource groups and deployments

## Step 1: Access SAP AI Core

1. **Log into SAP BTP Cockpit**
   - Go to your SAP BTP Cockpit
   - Navigate to your subaccount
   - Find the SAP AI Core service

2. **Enable SAP AI Core**
   - If not already enabled, create a new service instance
   - Choose the appropriate plan (e.g., Standard or Enterprise)

## Step 2: Create Resource Group

1. **Navigate to Resource Groups**
   - In SAP AI Core, go to "Resource Groups"
   - Click "Create Resource Group"

2. **Configure Resource Group**
   ```
   Name: contract-validator-rg
   Description: Resource group for contract validation AI workloads
   ```

3. **Note the Resource Group ID**
   - You'll need this for the `SAP_AI_CORE_RESOURCE_GROUP` environment variable

## Step 3: Deploy Language Model

### Option A: Deploy Pre-built Model

1. **Go to Model Deployments**
   - Navigate to "Model Deployments" in your resource group
   - Click "Create Deployment"

2. **Select Model**
   - Choose a language model (e.g., GPT-4, Claude, or other LLM)
   - Configure the deployment settings

3. **Configure Deployment**
   ```
   Name: contract-validator-llm
   Model: [Select your preferred LLM]
   Configuration: Standard
   ```

### Option B: Deploy Custom Model

1. **Prepare Model Artifact**
   - Create a Docker image with your custom model
   - Push to a container registry

2. **Create Deployment**
   - Use the custom model configuration
   - Set appropriate resource limits

## Step 4: Get Credentials

### Get API URL
- The SAP AI Core URL is typically: `https://api.ai.prod.eu-central-1.aws.ml.hana.ondemand.com`
- Check your specific region and instance

### Get Authentication Token

1. **Using SAP BTP CLI**
   ```bash
   # Install SAP BTP CLI
   npm install -g @sap/cf-cli

   # Login to your BTP account
   cf login -a https://api.cf.eu10.hana.ondemand.com

   # Get service key
   cf create-service-key ai-core-instance contract-validator-key
   cf service-key ai-core-instance contract-validator-key
   ```

2. **Using SAP AI Core UI**
   - Go to "Service Keys" in your AI Core instance
   - Create a new service key
   - Copy the authentication token

### Get Deployment ID
- After creating the deployment, note the deployment ID
- This will be used in the `SAP_AI_CORE_DEPLOYMENT_ID` environment variable

## Step 5: Configure Application

1. **Update Environment Variables**
   ```bash
   # Copy the example file
   cp env.example .env

   # Edit .env file with your credentials
   SAP_AI_CORE_URL=https://api.ai.prod.eu-central-1.aws.ml.hana.ondemand.com
   SAP_AI_CORE_TOKEN=your-authentication-token
   SAP_AI_CORE_RESOURCE_GROUP=contract-validator-rg
   SAP_AI_CORE_DEPLOYMENT_ID=your-deployment-id
   ```

2. **Test Configuration**
   ```bash
   # Run the application
   streamlit run app.py

   # Upload test contracts and run validation
   ```

## Step 6: Verify Integration

1. **Upload Test Data**
   - Use the sample contracts in `sample_data/`
   - Upload both contracts to the application

2. **Run Validation**
   - Go to "Run Validation"
   - Select both contracts
   - Click "Run Validation"

3. **Check Results**
   - Verify that discrepancies are detected
   - Check that insights are generated
   - Confirm the model is responding correctly

## Troubleshooting

### Common Issues

1. **Authentication Error**
   - Verify your token is valid and not expired
   - Check that you have proper permissions
   - Ensure the token format is correct

2. **Deployment Not Found**
   - Verify the deployment ID is correct
   - Check that the deployment is active
   - Ensure the deployment is in the correct resource group

3. **Connection Timeout**
   - Check your network connectivity
   - Verify the SAP AI Core URL is correct
   - Ensure firewall rules allow the connection

4. **Resource Group Access**
   - Verify you have access to the resource group
   - Check that the resource group exists
   - Ensure proper permissions are set

### Debug Mode

Enable debug mode to get more detailed logs:
```bash
# Set debug mode in .env
DEBUG=True
```

### Fallback Mode

The application includes a fallback mode that works without SAP AI Core:
- If SAP AI Core is not configured, it will use simulated responses
- This allows testing the application without full SAP AI Core setup
- Check the logs for fallback mode messages

## Security Best Practices

1. **Token Management**
   - Rotate tokens regularly
   - Use service keys with minimal required permissions
   - Never commit tokens to version control

2. **Network Security**
   - Use HTTPS for all communications
   - Implement proper firewall rules
   - Consider using VPN for secure connections

3. **Access Control**
   - Implement proper user authentication
   - Use role-based access control
   - Monitor access logs

## Performance Optimization

1. **Model Selection**
   - Choose appropriate model size for your use case
   - Consider cost vs. performance trade-offs
   - Monitor response times

2. **Resource Allocation**
   - Configure appropriate resource limits
   - Monitor resource usage
   - Scale as needed

3. **Caching**
   - Implement response caching for similar requests
   - Consider using Redis or similar for caching
   - Cache validation results

## Support

For additional help:
- Check SAP AI Core documentation
- Review SAP BTP support resources
- Contact your SAP administrator
- Create issues in the application repository 