"""
LangChain Basic Concepts Demonstration
This module demonstrates fundamental LangChain concepts
"""

from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()

def demonstrate_llm_basic():
    """
    Demonstrates basic LLM usage without chains
    """
    
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Error: OPENAI_API_KEY not found")
        return
    
    print("\n" + "="*70)
    print("🎓 LangChain Basic Concepts")
    print("="*70)
    
    # 1. Basic LLM Usage
    print("\n1️⃣  Basic LLM (Language Model) Usage")
    print("-"*70)
    
    llm = OpenAI(api_key=api_key, temperature=0.7)
    response = llm("What is the capital of India?")
    print(f"Question: What is the capital of India?\nAnswer: {response}\n")
    
    # 2. Prompt Template
    print("\n2️⃣  Using Prompt Templates")
    print("-"*70)
    
    template = PromptTemplate(
        input_variables=["country"],
        template="Tell me about the geography of {country}. Include major rivers, mountains, and climate."
    )
    
    prompt = template.format(country="India")
    print(f"Formatted Prompt:\n{prompt}\n")
    
    response = llm(prompt)
    print(f"Response: {response[:200]}...\n")
    
    # 3. Temperature Comparison
    print("\n3️⃣  Temperature Effect on Responses")
    print("-"*70)
    
    print("Same question with different temperatures:\n")
    
    # Low temperature (deterministic)
    llm_deterministic = OpenAI(api_key=api_key, temperature=0.0)
    response_det = llm_deterministic("Give me one interesting fact about India in one sentence.")
    print(f"Temperature 0.0 (Deterministic):\n{response_det}\n")
    
    # High temperature (creative)
    llm_creative = OpenAI(api_key=api_key, temperature=1.0)
    response_cre = llm_creative("Give me one interesting fact about India in one sentence.")
    print(f"Temperature 1.0 (Creative):\n{response_cre}\n")
    
    print("="*70)


if __name__ == "__main__":
    demonstrate_llm_basic()
