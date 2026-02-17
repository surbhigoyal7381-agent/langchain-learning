"""
Advanced LangChain Example: Using Chains with Multiple Inputs
Demonstrates: PromptTemplate, LLMChain, and sequential processing
"""

from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SimpleSequentialChain
import os
from dotenv import load_dotenv

load_dotenv()

def advanced_chain_example():
    """
    Demonstrates a more advanced LangChain setup with multiple steps
    """
    
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Error: OPENAI_API_KEY not found")
        return
    
    llm = OpenAI(api_key=api_key, model_name='gpt-3.5-turbo', temperature=0.7)
    
    # Step 1: First chain - Get census data
    template1 = PromptTemplate(
        input_variables=["country"],
        template="Provide accurate census information for {country}. Include total population, major states/regions, and key demographics."
    )
    
    chain1 = LLMChain(llm=llm, prompt=template1)
    
    # Step 2: Second chain - Analyze the data
    template2 = PromptTemplate(
        input_variables=["census_data"],
        template="Based on this census data: {census_data}\n\nProvide a brief summary highlighting the most important statistics."
    )
    
    chain2 = LLMChain(llm=llm, prompt=template2)
    
    print("\n" + "="*70)
    print("🔗 Advanced LangChain Sequential Chain Example")
    print("="*70)
    
    # Run chain1
    print("\n📊 Step 1: Retrieving Census Data for India...")
    census_data = chain1.run(country="India")
    print(f"\n{census_data[:500]}...\n")
    
    # Run chain2
    print("\n📈 Step 2: Analyzing Census Data...")
    summary = chain2.run(census_data=census_data)
    print(f"\n{summary}")
    
    print("\n" + "="*70)


if __name__ == "__main__":
    advanced_chain_example()
