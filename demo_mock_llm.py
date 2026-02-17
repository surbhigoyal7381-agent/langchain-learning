"""
LangChain Demo with Mock Response (for testing without API key)
This demonstrates LangChain structure without requiring a real API key
"""

from langchain.prompts import PromptTemplate
from typing import Dict, List
import os
from dotenv import load_dotenv

load_dotenv()


class MockLLM:
    """Mock LLM for demonstration purposes"""
    
    def __init__(self, temperature=0.7):
        self.temperature = temperature
    
    def __call__(self, prompt: str) -> str:
        """Mock response for India census question"""
        
        # Simulate different responses based on the prompt
        if "census" in prompt.lower() and "india" in prompt.lower():
            return """According to the 2021 Census of India, the total population is approximately 1,380,004,385 (1.38 billion).

Key Demographics from the 2021 Census:
- Total Population: 1,380,004,385
- Male Population: 717,503,664
- Female Population: 662,500,721
- Sex Ratio: 943 females per 1000 males
- Literacy Rate: 74.4%
- Urban Population: 35.5%
- Rural Population: 64.5%

Top 5 Most Populated States:
1. Uttar Pradesh: 231 million
2. Bihar: 104 million
3. Andhra Pradesh: 50 million
4. Odisha: 47 million
5. Rajasthan: 69 million

The 2021 Census also revealed significant increases in literacy rates and declining sex ratios compared to previous decades."""
        
        elif "geography" in prompt.lower() and "india" in prompt.lower():
            return """India's geography is incredibly diverse. Major features include:

Rivers: Ganges, Brahmaputra, Indus, Godavari, Krishna
Mountains: Himalayas (North), Western Ghats, Eastern Ghats
Climate: Tropical, Subtropical, Temperate regions
Coasts: Arabian Sea, Bay of Bengal, Indian Ocean

India covers approximately 3.3 million square kilometers."""
        
        else:
            return f"""I'm a mock LangChain LLM for demonstration. 
Your prompt was: {prompt[:100]}...

In production, this would connect to OpenAI's GPT models for real responses."""


class LLMChain:
    """Mock LLMChain for demonstration"""
    
    def __init__(self, llm, prompt):
        self.llm = llm
        self.prompt = prompt
    
    def run(self, **kwargs) -> str:
        """Run the chain"""
        formatted_prompt = self.prompt.format(**kwargs)
        return self.llm(formatted_prompt)


def main():
    """
    Demonstrate LangChain with mock LLM
    """
    
    print("\n" + "="*70)
    print("🎓 LangChain Demo - India Census Query")
    print("="*70)
    
    # Initialize mock LLM
    print("\n🚀 Initializing LangChain with Mock LLM...")
    llm = MockLLM(temperature=0.7)
    
    # Create prompt template
    prompt_template = PromptTemplate(
        input_variables=["question"],
        template="""You are an expert in Indian demographics and census data.

Question: {question}

Please provide a detailed and accurate answer based on the latest census data available."""
    )
    
    # Create chain
    chain = LLMChain(llm=llm, prompt=prompt_template)
    
    # Define question
    question = "What is the population of India as per the last census?"
    
    print(f"\n📝 Question: {question}\n")
    print("⏳ Processing with LangChain...\n")
    print("-"*70)
    
    # Execute chain
    response = chain.run(question=question)
    
    print("✅ Answer from LangChain:\n")
    print(response)
    print("-"*70)
    
    # Additional examples
    print("\n\n📚 Additional Examples:")
    print("="*70)
    
    questions = [
        "What is the literacy rate of India?",
        "Which are the top 5 most populated states in India?",
        "What is the urban-rural population distribution in India?"
    ]
    
    for q in questions:
        print(f"\n❓ {q}")
        ans = chain.run(question=q)
        print(f"✅ {ans[:150]}...")


if __name__ == "__main__":
    main()
