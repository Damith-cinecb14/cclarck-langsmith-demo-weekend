 Multi-Agent AI Question & Answering System

 A sophisticated AI dashboard that leverages LangGraph for agent orchestration,OpenAI for natural conversation, and Hugging Face for high-precision extractive question answering.
 This project demonstrates a hybrid architecture that separates creative dialogue from factual data retrieval.

 Key FeaturesAgentic Workflow:

 Utilizes a StateGraph to manage transitions between a Router Agent and specialized task agents.
 Intelligent Routing: Automatically classifies user intent to determine if the query requires real-time web searching or direct response.
 Real-time Web Search: Integrated with Tavily Search to provide up-to-date information through the News Agent.
 Precision QA Engine: Employs the mdeberta-v3-base-squad2 model for extractive answering, ensuring facts are pulled directly from provided context.
 State Management: Uses a TypedDict (AgenState) as a centralized "shared brain" to maintain data consistency across the graph.

Component,Technology

Frontend,Streamlit
Orchestration,LangGraph & LangChain
LLMs,OpenAI (GPT-3.5-Turbo / GPT-4.1-mini)
NLP Pipeline,Hugging Face Transformers
Search Tool,Tavily AI
Environment,Python 3.10

How it Works

State Initialization: The system initializes a state containing input, route, and response.

Routing: The router_agent analyzes the input and decides the best path (e.g., "news" or "general").

Execution: The selected agent (like news_agent) executes its task, utilizing tools like web search if necessary.

Extraction: For document-heavy tasks, the qa_model scans text to find specific, high-confidence answers.