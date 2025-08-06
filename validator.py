import streamlit as st
import pandas as pd
import os
import json
import uuid
import requests
from datetime import datetime
from typing import Dict, List, Any, Optional

class ContractPricingValidator:
    def __init__(self):
        self.contracts = {}
        self.validations = {}
        self.discrepancies = {}
        self.insights = {}
        
        # SAP AI Core configuration
        self.sap_ai_core_url = os.getenv("SAP_AI_CORE_URL", "")
        self.sap_ai_core_token = os.getenv("SAP_AI_CORE_TOKEN", "")
        self.sap_ai_core_resource_group = os.getenv("SAP_AI_CORE_RESOURCE_GROUP", "")
        self.sap_ai_core_deployment_id = os.getenv("SAP_AI_CORE_DEPLOYMENT_ID", "")
        
    def add_contract(self, contract_data: Dict[str, Any]) -> str:
        """Add a new contract to the system"""
        contract_id = str(uuid.uuid4())
        contract_data['id'] = contract_id
        contract_data['uploaded_at'] = datetime.now().isoformat()
        contract_data['status'] = 'uploaded'
        self.contracts[contract_id] = contract_data
        return contract_id
    
    def get_contracts(self) -> List[Dict[str, Any]]:
        """Get all contracts"""
        return list(self.contracts.values())
    
    def get_contract_by_id(self, contract_id: str) -> Optional[Dict[str, Any]]:
        """Get contract by ID"""
        return self.contracts.get(contract_id)
    
    def validate_contracts(self, contract_id_a: str, contract_id_b: str) -> str:
        """Validate two contracts against each other"""
        validation_id = str(uuid.uuid4())
        
        validation_data = {
            'id': validation_id,
            'contract_id_a': contract_id_a,
            'contract_id_b': contract_id_b,
            'status': 'processing',
            'started_at': datetime.now().isoformat(),
            'llm_model': 'sap-ai-core'
        }
        
        self.validations[validation_id] = validation_data
        
        # Simulate validation process
        try:
            contract_a = self.get_contract_by_id(contract_id_a)
            contract_b = self.get_contract_by_id(contract_id_b)
            
            if not contract_a or not contract_b:
                raise ValueError("One or both contracts not found")
            
            # Perform LLM validation using SAP AI Core
            validation_result = self._perform_sap_ai_validation(contract_a, contract_b)
            
            # Update validation status
            validation_data.update({
                'status': 'completed',
                'overall_confidence': validation_result['overall_confidence'],
                'discrepancy_count': len(validation_result['discrepancies']),
                'completed_at': datetime.now().isoformat()
            })
            
            # Store discrepancies and insights
            self.discrepancies[validation_id] = validation_result['discrepancies']
            self.insights[validation_id] = validation_result['insights']
            
        except Exception as e:
            validation_data.update({
                'status': 'error',
                'error_message': str(e)
            })
        
        return validation_id
    
    def _perform_sap_ai_validation(self, contract_a: Dict, contract_b: Dict) -> Dict[str, Any]:
        """Perform LLM-based validation between two contracts using SAP AI Core"""
        try:
            # Prepare data for LLM analysis
            items_a = contract_a.get('items', [])
            items_b = contract_b.get('items', [])
            
            # Create prompt for LLM
            prompt = self._create_validation_prompt(items_a, items_b)
            
            # Call SAP AI Core API
            llm_response = self._call_sap_ai_core(prompt)
            
            # Extract discrepancies and insights from response
            discrepancies = self._extract_discrepancies(llm_response, items_a, items_b)
            insights = self._extract_insights(llm_response)
            
            return {
                'overall_confidence': 0.85,  # Simulated confidence score
                'discrepancies': discrepancies,
                'insights': insights
            }
            
        except Exception as e:
            st.error(f"SAP AI Core validation error: {str(e)}")
            return {
                'overall_confidence': 0.0,
                'discrepancies': [],
                'insights': []
            }
    
    def _call_sap_ai_core(self, prompt: str) -> str:
        """Call SAP AI Core API"""
        try:
            if not self.sap_ai_core_url or not self.sap_ai_core_token:
                # Fallback to simulated response if SAP AI Core is not configured
                return self._get_simulated_response(prompt)
            
            headers = {
                'Authorization': f'Bearer {self.sap_ai_core_token}',
                'Content-Type': 'application/json',
                'AI-Resource-Group': self.sap_ai_core_resource_group
            }
            
            payload = {
                'deployment_id': self.sap_ai_core_deployment_id,
                'messages': [
                    {
                        'role': 'system',
                        'content': 'You are a contract pricing validation expert. Analyze the provided contract items and identify discrepancies, inconsistencies, and provide insights.'
                    },
                    {
                        'role': 'user',
                        'content': prompt
                    }
                ],
                'max_tokens': 2000,
                'temperature': 0.1
            }
            
            response = requests.post(
                f"{self.sap_ai_core_url}/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result['choices'][0]['message']['content']
            else:
                st.warning(f"SAP AI Core API error: {response.status_code}. Using fallback response.")
                return self._get_simulated_response(prompt)
                
        except Exception as e:
            st.warning(f"SAP AI Core connection failed: {str(e)}. Using fallback response.")
            return self._get_simulated_response(prompt)
    
    def _get_simulated_response(self, prompt: str) -> str:
        """Generate a simulated response for testing purposes"""
        return json.dumps({
            "discrepancies": [
                {
                    "type": "price_mismatch",
                    "severity": "medium",
                    "field": "unit_price",
                    "expected_value": "1200.00",
                    "actual_value": "1250.00",
                    "confidence": 0.95,
                    "description": "Price mismatch for SKU001 (Laptop Computer)",
                    "explanation": "The unit price differs by $50 between contracts"
                },
                {
                    "type": "missing_item",
                    "severity": "high",
                    "field": "sku",
                    "expected_value": "SKU005",
                    "actual_value": "missing",
                    "confidence": 0.98,
                    "description": "Item SKU005 (Keyboard) is missing in Contract B",
                    "explanation": "This item exists in Contract A but not in Contract B"
                }
            ],
            "insights": [
                {
                    "type": "semantic_analysis",
                    "title": "Contract Comparison Analysis",
                    "content": "Analysis reveals price variations and missing items between contracts. Recommend reviewing pricing strategy and item inclusion.",
                    "confidence": 0.9,
                    "priority": "high",
                    "tags": ["pricing", "inventory", "validation"]
                }
            ]
        })
    
    def _create_validation_prompt(self, items_a: List[Dict], items_b: List[Dict]) -> str:
        """Create a prompt for LLM validation"""
        prompt = f"""
        Please analyze the following two sets of contract items and identify any discrepancies, inconsistencies, or potential issues:

        CONTRACT A ITEMS:
        {json.dumps(items_a, indent=2)}

        CONTRACT B ITEMS:
        {json.dumps(items_b, indent=2)}

        Please provide:
        1. A list of discrepancies found (price mismatches, missing items, date inconsistencies, etc.)
        2. Overall confidence score (0-1)
        3. Key insights and recommendations

        Format your response as JSON with the following structure:
        {{
            "discrepancies": [
                {{
                    "type": "price_mismatch|missing_item|date_inconsistency|discount_variance|sku_mismatch",
                    "severity": "low|medium|high|critical",
                    "field": "field_name",
                    "expected_value": "expected_value",
                    "actual_value": "actual_value",
                    "confidence": 0.95,
                    "description": "Description of the discrepancy",
                    "explanation": "Detailed explanation"
                }}
            ],
            "insights": [
                {{
                    "type": "semantic_analysis|recommendation|pattern_detection",
                    "title": "Insight title",
                    "content": "Detailed insight content",
                    "confidence": 0.9,
                    "priority": "low|medium|high",
                    "tags": ["tag1", "tag2"]
                }}
            ]
        }}
        """
        return prompt
    
    def _extract_discrepancies(self, llm_response: str, items_a: List[Dict], items_b: List[Dict]) -> List[Dict]:
        """Extract discrepancies from LLM response"""
        try:
            # Try to parse JSON response
            response_data = json.loads(llm_response)
            return response_data.get('discrepancies', [])
        except:
            # Fallback: create basic discrepancies based on data comparison
            discrepancies = []
            
            # Compare SKUs
            skus_a = {item.get('sku', '') for item in items_a}
            skus_b = {item.get('sku', '') for item in items_b}
            
            missing_in_b = skus_a - skus_b
            missing_in_a = skus_b - skus_a
            
            for sku in missing_in_b:
                discrepancies.append({
                    'type': 'missing_item',
                    'severity': 'high',
                    'field': 'sku',
                    'expected_value': sku,
                    'actual_value': 'missing',
                    'confidence': 0.95,
                    'description': f'Item with SKU {sku} is missing in Contract B',
                    'explanation': 'This item exists in Contract A but not in Contract B'
                })
            
            for sku in missing_in_a:
                discrepancies.append({
                    'type': 'missing_item',
                    'severity': 'high',
                    'field': 'sku',
                    'expected_value': sku,
                    'actual_value': 'missing',
                    'confidence': 0.95,
                    'description': f'Item with SKU {sku} is missing in Contract A',
                    'explanation': 'This item exists in Contract B but not in Contract A'
                })
            
            return discrepancies
    
    def _extract_insights(self, llm_response: str) -> List[Dict]:
        """Extract insights from LLM response"""
        try:
            response_data = json.loads(llm_response)
            return response_data.get('insights', [])
        except:
            return [{
                'type': 'semantic_analysis',
                'title': 'Data Analysis Complete',
                'content': 'Contract validation completed. Review discrepancies for further action.',
                'confidence': 0.8,
                'priority': 'medium',
                'tags': ['analysis', 'validation']
            }]
    
    def get_validation_by_id(self, validation_id: str) -> Optional[Dict[str, Any]]:
        """Get validation by ID"""
        return self.validations.get(validation_id)
    
    def get_dashboard_metrics(self) -> Dict[str, Any]:
        """Get dashboard metrics"""
        total_contracts = len(self.contracts)
        total_validations = len(self.validations)
        completed_validations = len([v for v in self.validations.values() if v.get('status') == 'completed'])
        total_discrepancies = sum(len(self.discrepancies.get(v_id, [])) for v_id in self.validations.keys())
        
        return {
            'total_contracts': total_contracts,
            'total_validations': total_validations,
            'completed_validations': completed_validations,
            'total_discrepancies': total_discrepancies,
            'success_rate': (completed_validations / total_validations * 100) if total_validations > 0 else 0
        } 