# LangChain Learning Repository

A comprehensive learning repository for understanding and mastering LangChain - the framework for developing applications powered by language models.

## 📚 What is LangChain?

LangChain is a framework for developing applications powered by language models. It enables applications to:
- Connect to language models (LLMs)
- Build complex chains and workflows
- Integrate with external data sources
- Create question-answering systems
- Automate complex tasks

## 🎯 Project Structure

```
langchain-learning/
├── main.py                      # Basic LangChain program (India census data)
├── advanced_chain_example.py    # Sequential chain demonstration
├── basic_concepts.py            # Fundamental LangChain concepts
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
├── Dockerfile                   # Docker container setup
├── docker-compose.yml           # Docker Compose configuration
└── README.md                    # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- OpenAI API Key (get from https://platform.openai.com/api-keys)
- Docker & Docker Compose (optional)

### Option 1: Local Python Setup

1. **Clone the repository:**
```bash
git clone https://github.com/surbhigoyal7381-agent/langchain-learning.git
cd langchain-learning
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

5. **Run the main program:**
```bash
python main.py
```

### Option 2: Docker Setup (Recommended)

1. **Create .env file:**
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

2. **Run with Docker Compose:**
```bash
docker-compose up --build
```

## 📖 Program Explanations

### 1. main.py - Basic India Census Query

**Purpose:** Demonstrates basic LangChain usage with a prompt about India's population census data.

**Key Concepts:**
- Loading environment variables
- Initializing OpenAI LLM
- Creating PromptTemplate
- Building LLMChain
- Executing the chain

**Output Example:**
```
📝 Question: What is the population of India as per the last census?

✅ Answer from LangChain:
According to the 2021 Census of India, the population is approximately 1.38 billion (1,380,004,385)...
```

### 2. advanced_chain_example.py - Sequential Chains

**Purpose:** Demonstrates more advanced LangChain patterns with multiple sequential chains.

**Key Concepts:**
- Multiple PromptTemplates
- Sequential chain execution
- Passing output from one chain to another
- Complex workflows

**How It Works:**
1. First chain retrieves census data for India
2. Second chain analyzes the retrieved data
3. Results are passed between chains

### 3. basic_concepts.py - LangChain Fundamentals

**Purpose:** Educational module covering core LangChain concepts.

**Topics Covered:**
- Basic LLM usage without chains
- PromptTemplate creation and formatting
- Temperature effects on responses
- Deterministic vs. Creative responses

## 🔑 Key LangChain Components

### LLM (Language Model)
```python
from langchain.llms import OpenAI

llm = OpenAI(
    api_key="your-api-key",
    model_name="gpt-3.5-turbo",
    temperature=0.7
)
```

### PromptTemplate
```python
from langchain.prompts import PromptTemplate

template = PromptTemplate(
    input_variables=["question"],
    template="Answer this: {question}"
)
```

### LLMChain
```python
from langchain.chains import LLMChain

chain = LLMChain(llm=llm, prompt=template)
response = chain.run(question="Your question here")
```

## 📊 Parameters Explained

### Temperature
- **0.0** - Deterministic, consistent answers
- **0.5** - Balanced, some variation
- **1.0** - Creative, highly varied answers

### Model Names
- `gpt-3.5-turbo` - Fast, cost-effective
- `gpt-4` - More capable, higher cost
- `gpt-4-turbo-preview` - Latest version

## 🔐 Security Best Practices

1. **Never commit .env files** - Store API keys safely
2. **Use environment variables** - Don't hardcode secrets
3. **Rotate API keys regularly** - For security
4. **Use least privilege** - Restrict API key permissions

## 📚 Learning Path

**Beginner:**
1. Start with `main.py` - Understand basic usage
2. Study `basic_concepts.py` - Learn fundamentals
3. Experiment with temperature and prompts

**Intermediate:**
1. Review `advanced_chain_example.py` - Sequential chains
2. Create your own PromptTemplates
3. Build custom chains for specific tasks

**Advanced:**
1. Integrate with external APIs
2. Build agents with tools
3. Implement memory and context management

## 🛠️ Common Use Cases

**Q&A Systems**
```python
chain.run(question="Your question about India")
```

**Summarization**
```python
chain.run(text="Long text to summarize")
```

**Translation**
```python
chain.run(text="Text to translate", target_language="Hindi")
```

**Classification**
```python
chain.run(text="Text to classify", categories="['positive', 'negative']")
```

## 🐛 Troubleshooting

### "OPENAI_API_KEY not found"
- Ensure `.env` file is created
- Verify key is correctly set in `.env`
- Check that `python-dotenv` is installed

### "Module not found: langchain"
```bash
pip install -r requirements.txt
```

### Connection Errors
- Check internet connection
- Verify OpenAI API status
- Ensure API key is valid and not expired

## 📝 Example Questions to Try

1. "What is the population of India as per the last census?"
2. "Explain the administrative divisions of India"
3. "What are the major industries in India?"
4. "Describe India's climate zones"
5. "List the top 10 populated cities in India"

## 🔗 Useful Resources

- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [LangChain GitHub Repository](https://github.com/langchain-ai/langchain)
- [LangChain Discord Community](https://discord.gg/langchain)

## 💡 Tips for Better Results

1. **Be specific in prompts** - More context leads to better answers
2. **Use system prompts** - Define the AI's role and constraints
3. **Chain operations** - Break complex tasks into steps
4. **Experiment with temperature** - Find the right balance
5. **Add constraints** - Limit response length, format, etc.

## 📄 License

MIT License - Feel free to use this project for learning and development.

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Add improvements or new examples
4. Submit a pull request

## 📞 Support

For questions or issues:
- Open an issue on GitHub
- Check existing issues and discussions
- Review LangChain documentation

---

**Made with ❤️ for LangChain learners everywhere**
