import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu
from validator import ContractPricingValidator

def show_dashboard(validator: ContractPricingValidator):
    """Display the dashboard page"""
    st.header("📊 Dashboard")
    
    # Get metrics
    metrics = validator.get_dashboard_metrics()
    
    # Display metrics in columns
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Total Contracts", metrics['total_contracts'])
    
    with col2:
        st.metric("Total Validations", metrics['total_validations'])
    
    with col3:
        st.metric("Completed Validations", metrics['completed_validations'])
    
    with col4:
        st.metric("Total Discrepancies", metrics['total_discrepancies'])
    
    with col5:
        st.metric("Success Rate", f"{metrics['success_rate']:.1f}%")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Validation Status Chart
        if metrics['total_validations'] > 0:
            status_data = {
                'Status': ['Completed', 'Processing', 'Error'],
                'Count': [
                    metrics['completed_validations'],
                    len([v for v in validator.validations.values() if v.get('status') == 'processing']),
                    len([v for v in validator.validations.values() if v.get('status') == 'error'])
                ]
            }
            df_status = pd.DataFrame(status_data)
            fig = px.pie(df_status, values='Count', names='Status', title='Validation Status Distribution')
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Recent Activity
        st.subheader("Recent Activity")
        recent_contracts = list(validator.contracts.values())[-5:]
        for contract in recent_contracts:
            st.write(f"📄 {contract.get('name', 'Unknown')} - {contract.get('uploaded_at', 'Unknown date')[:10]}")

def show_upload_contracts(validator: ContractPricingValidator):
    """Display the upload contracts page"""
    st.header("📤 Upload Contracts")
    
    with st.form("upload_form"):
        contract_name = st.text_input("Contract Name", placeholder="Enter contract name")
        contract_id = st.text_input("Contract ID", placeholder="Enter contract ID")
        source = st.selectbox("Source", ["QT", "ECS_PQA", "Other"])
        
        uploaded_file = st.file_uploader(
            "Upload Contract File",
            type=['csv', 'xlsx', 'xls', 'json'],
            help="Upload CSV, Excel, or JSON files"
        )
        
        submitted = st.form_submit_button("Upload Contract")
        
        if submitted and uploaded_file is not None:
            if not contract_name or not contract_id:
                st.error("Please provide both contract name and contract ID")
                return
            
            try:
                # Read file based on type
                if uploaded_file.name.endswith('.csv'):
                    df = pd.read_csv(uploaded_file)
                elif uploaded_file.name.endswith(('.xlsx', '.xls')):
                    df = pd.read_excel(uploaded_file)
                elif uploaded_file.name.endswith('.json'):
                    df = pd.read_json(uploaded_file)
                else:
                    st.error("Unsupported file format")
                    return
                
                # Convert DataFrame to list of dictionaries
                items = df.to_dict('records')
                
                # Create contract data
                contract_data = {
                    'name': contract_name,
                    'contractId': contract_id,
                    'source': source,
                    'fileName': uploaded_file.name,
                    'fileSize': len(uploaded_file.getvalue()),
                    'fileType': uploaded_file.name.split('.')[-1],
                    'items': items
                }
                
                # Add contract to validator
                contract_id = validator.add_contract(contract_data)
                
                st.success(f"Contract '{contract_name}' uploaded successfully!")
                st.json(contract_data)
                
            except Exception as e:
                st.error(f"Error uploading file: {str(e)}")

def show_view_contracts(validator: ContractPricingValidator):
    """Display the view contracts page"""
    st.header("📋 View Contracts")
    
    contracts = validator.get_contracts()
    
    if not contracts:
        st.info("No contracts uploaded yet. Please upload some contracts first.")
        return
    
    # Create DataFrame for display
    contracts_df = pd.DataFrame([
        {
            'ID': contract.get('contractId', 'N/A'),
            'Name': contract.get('name', 'N/A'),
            'Source': contract.get('source', 'N/A'),
            'Items Count': len(contract.get('items', [])),
            'Status': contract.get('status', 'N/A'),
            'Uploaded': contract.get('uploaded_at', 'N/A')[:10] if contract.get('uploaded_at') else 'N/A'
        }
        for contract in contracts
    ])
    
    # Display contracts table
    st.dataframe(contracts_df, use_container_width=True)
    
    # Contract details
    if contracts:
        st.subheader("Contract Details")
        selected_contract_id = st.selectbox(
            "Select a contract to view details:",
            options=[c.get('contractId') for c in contracts]
        )
        
        if selected_contract_id:
            selected_contract = next((c for c in contracts if c.get('contractId') == selected_contract_id), None)
            if selected_contract:
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write("**Contract Information:**")
                    st.write(f"Name: {selected_contract.get('name')}")
                    st.write(f"ID: {selected_contract.get('contractId')}")
                    st.write(f"Source: {selected_contract.get('source')}")
                    st.write(f"Status: {selected_contract.get('status')}")
                    st.write(f"Items: {len(selected_contract.get('items', []))}")
                
                with col2:
                    st.write("**File Information:**")
                    st.write(f"File: {selected_contract.get('fileName')}")
                    st.write(f"Type: {selected_contract.get('fileType')}")
                    st.write(f"Size: {selected_contract.get('fileSize')} bytes")
                    st.write(f"Uploaded: {selected_contract.get('uploaded_at')}")
                
                # Show items table
                items = selected_contract.get('items', [])
                if items:
                    st.subheader("Contract Items")
                    items_df = pd.DataFrame(items)
                    st.dataframe(items_df, use_container_width=True)

def show_run_validation(validator: ContractPricingValidator):
    """Display the run validation page"""
    st.header("🔍 Run Validation")
    
    contracts = validator.get_contracts()
    
    if len(contracts) < 2:
        st.warning("You need at least 2 contracts to run validation. Please upload more contracts.")
        return
    
    with st.form("validation_form"):
        st.write("Select two contracts to compare:")
        
        col1, col2 = st.columns(2)
        
        with col1:
            contract_a = st.selectbox(
                "Contract A",
                options=contracts,
                format_func=lambda x: f"{x.get('name')} ({x.get('contractId')})"
            )
        
        with col2:
            contract_b = st.selectbox(
                "Contract B",
                options=contracts,
                format_func=lambda x: f"{x.get('name')} ({x.get('contractId')})"
            )
        
        if contract_a and contract_b and contract_a.get('id') == contract_b.get('id'):
            st.error("Please select two different contracts for comparison")
            return
        
        submitted = st.form_submit_button("Run Validation")
        
        if submitted and contract_a and contract_b:
            with st.spinner("Running validation..."):
                try:
                    validation_id = validator.validate_contracts(contract_a['id'], contract_b['id'])
                    validation = validator.get_validation_by_id(validation_id)
                    
                    if validation:
                        st.success("Validation completed successfully!")
                        
                        # Show validation results
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            st.metric("Status", validation.get('status', 'Unknown'))
                        
                        with col2:
                            st.metric("Confidence", f"{validation.get('overall_confidence', 0):.2f}")
                        
                        with col3:
                            st.metric("Discrepancies", validation.get('discrepancy_count', 0))
                        
                        # Show discrepancies
                        discrepancies = validator.discrepancies.get(validation_id, [])
                        if discrepancies:
                            st.subheader("Discrepancies Found")
                            for i, disc in enumerate(discrepancies):
                                with st.expander(f"Discrepancy {i+1}: {disc.get('type', 'Unknown')}"):
                                    st.write(f"**Severity:** {disc.get('severity', 'Unknown')}")
                                    st.write(f"**Field:** {disc.get('field', 'Unknown')}")
                                    st.write(f"**Expected:** {disc.get('expected_value', 'Unknown')}")
                                    st.write(f"**Actual:** {disc.get('actual_value', 'Unknown')}")
                                    st.write(f"**Description:** {disc.get('description', 'No description')}")
                                    st.write(f"**Explanation:** {disc.get('explanation', 'No explanation')}")
                        
                        # Show insights
                        insights = validator.insights.get(validation_id, [])
                        if insights:
                            st.subheader("Insights")
                            for insight in insights:
                                with st.expander(f"{insight.get('title', 'Insight')}"):
                                    st.write(f"**Type:** {insight.get('type', 'Unknown')}")
                                    st.write(f"**Priority:** {insight.get('priority', 'Unknown')}")
                                    st.write(f"**Content:** {insight.get('content', 'No content')}")
                                    st.write(f"**Tags:** {', '.join(insight.get('tags', []))}")
                
                except Exception as e:
                    st.error(f"Validation failed: {str(e)}")

def show_view_results(validator: ContractPricingValidator):
    """Display the view results page"""
    st.header("📊 View Results")
    
    validations = list(validator.validations.values())
    
    if not validations:
        st.info("No validations have been run yet. Please run a validation first.")
        return
    
    # Create DataFrame for validations
    validations_df = pd.DataFrame([
        {
            'ID': validation.get('id', 'N/A')[:8] + '...',
            'Contract A': validator.get_contract_by_id(validation.get('contract_id_a', '')).get('name', 'N/A') if validation.get('contract_id_a') else 'N/A',
            'Contract B': validator.get_contract_by_id(validation.get('contract_id_b', '')).get('name', 'N/A') if validation.get('contract_id_b') else 'N/A',
            'Status': validation.get('status', 'N/A'),
            'Confidence': f"{validation.get('overall_confidence', 0):.2f}" if validation.get('overall_confidence') else 'N/A',
            'Discrepancies': validation.get('discrepancy_count', 0),
            'Started': validation.get('started_at', 'N/A')[:10] if validation.get('started_at') else 'N/A'
        }
        for validation in validations
    ])
    
    st.dataframe(validations_df, use_container_width=True)
    
    # Validation details
    if validations:
        st.subheader("Validation Details")
        selected_validation_id = st.selectbox(
            "Select a validation to view details:",
            options=[v.get('id') for v in validations]
        )
        
        if selected_validation_id:
            selected_validation = validator.get_validation_by_id(selected_validation_id)
            if selected_validation:
                # Show validation info
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write("**Validation Information:**")
                    st.write(f"Status: {selected_validation.get('status')}")
                    st.write(f"Model: {selected_validation.get('llm_model')}")
                    st.write(f"Started: {selected_validation.get('started_at')}")
                    if selected_validation.get('completed_at'):
                        st.write(f"Completed: {selected_validation.get('completed_at')}")
                
                with col2:
                    st.write("**Results:**")
                    st.write(f"Confidence: {selected_validation.get('overall_confidence', 0):.2f}")
                    st.write(f"Discrepancies: {selected_validation.get('discrepancy_count', 0)}")
                
                # Show discrepancies
                discrepancies = validator.discrepancies.get(selected_validation_id, [])
                if discrepancies:
                    st.subheader("Discrepancies")
                    disc_df = pd.DataFrame(discrepancies)
                    st.dataframe(disc_df, use_container_width=True)
                
                # Show insights
                insights = validator.insights.get(selected_validation_id, [])
                if insights:
                    st.subheader("Insights")
                    insights_df = pd.DataFrame(insights)
                    st.dataframe(insights_df, use_container_width=True)

def show_reports(validator: ContractPricingValidator):
    """Display the reports page"""
    st.header("📈 Reports")
    
    # Summary statistics
    metrics = validator.get_dashboard_metrics()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Summary Statistics")
        st.write(f"Total Contracts: {metrics['total_contracts']}")
        st.write(f"Total Validations: {metrics['total_validations']}")
        st.write(f"Success Rate: {metrics['success_rate']:.1f}%")
        st.write(f"Total Discrepancies: {metrics['total_discrepancies']}")
    
    with col2:
        # Generate charts
        if metrics['total_validations'] > 0:
            # Validation status pie chart
            status_data = {
                'Status': ['Completed', 'Processing', 'Error'],
                'Count': [
                    metrics['completed_validations'],
                    len([v for v in validator.validations.values() if v.get('status') == 'processing']),
                    len([v for v in validator.validations.values() if v.get('status') == 'error'])
                ]
            }
            df_status = pd.DataFrame(status_data)
            fig = px.pie(df_status, values='Count', names='Status', title='Validation Status Distribution')
            st.plotly_chart(fig, use_container_width=True)
    
    # Discrepancy analysis
    if validator.discrepancies:
        st.subheader("Discrepancy Analysis")
        
        all_discrepancies = []
        for validation_id, discrepancies in validator.discrepancies.items():
            for disc in discrepancies:
                disc['validation_id'] = validation_id
                all_discrepancies.append(disc)
        
        if all_discrepancies:
            disc_df = pd.DataFrame(all_discrepancies)
            
            # Severity distribution
            col1, col2 = st.columns(2)
            
            with col1:
                severity_counts = disc_df['severity'].value_counts()
                fig = px.bar(x=severity_counts.index, y=severity_counts.values, title='Discrepancy Severity Distribution')
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                type_counts = disc_df['type'].value_counts()
                fig = px.bar(x=type_counts.index, y=type_counts.values, title='Discrepancy Type Distribution')
                st.plotly_chart(fig, use_container_width=True)
    
    # Export functionality
    st.subheader("Export Data")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Export Contracts"):
            contracts_df = pd.DataFrame(validator.get_contracts())
            csv = contracts_df.to_csv(index=False)
            st.download_button(
                label="Download Contracts CSV",
                data=csv,
                file_name="contracts_export.csv",
                mime="text/csv"
            )
    
    with col2:
        if st.button("Export Validations"):
            validations_df = pd.DataFrame(list(validator.validations.values()))
            csv = validations_df.to_csv(index=False)
            st.download_button(
                label="Download Validations CSV",
                data=csv,
                file_name="validations_export.csv",
                mime="text/csv"
            )
    
    with col3:
        if st.button("Export Discrepancies"):
            all_discrepancies = []
            for validation_id, discrepancies in validator.discrepancies.items():
                for disc in discrepancies:
                    disc['validation_id'] = validation_id
                    all_discrepancies.append(disc)
            
            if all_discrepancies:
                disc_df = pd.DataFrame(all_discrepancies)
                csv = disc_df.to_csv(index=False)
                st.download_button(
                    label="Download Discrepancies CSV",
                    data=csv,
                    file_name="discrepancies_export.csv",
                    mime="text/csv"
                ) 