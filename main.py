from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def main():
    """
    Main function to demonstrate LangChain basic usage
    Answers: "What is the population of India as per the last census?"
    """
    
    # Get API key from environment
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Error: OPENAI_API_KEY not found in environment variables")
        print("Please set your OpenAI API key in the .env file")
        return
    
    # Initialize the LLM (Language Learning Model)
    print("🚀 Initializing LangChain with OpenAI LLM...")
    llm = OpenAI(
        api_key=api_key,
        model_name=os.getenv('MODEL_NAME', 'gpt-3.5-turbo'),
        temperature=0.7  # Controls creativity (0 = deterministic, 1 = creative)
    )
    
    # Create a prompt template
    prompt_template = PromptTemplate(
        input_variables=["question"],
        template="""You are an expert in Indian demographics and census data.
        
Question: {question}

Please provide a detailed and accurate answer based on the latest census data available."""
    )
    
    # Create a chain combining the LLM and prompt
    chain = LLMChain(llm=llm, prompt=prompt_template)
    
    # Define the question
    question = "What is the population of India as per the last census?"
    
    print("\n" + "="*70)
    print("🔍 LangChain Query Execution")
    print("="*70)
    print(f"\n📝 Question: {question}\n")
    print("⏳ Processing with LangChain + OpenAI...\n")
    
    try:
        # Execute the chain
        response = chain.run(question=question)
        
        print("-"*70)
        print("✅ Answer from LangChain:\n")
        print(response)
        print("-"*70)
        
        return response
        
    except Exception as e:
        print(f"❌ Error occurred: {str(e)}")
        return None


if __name__ == "__main__":
    main()
