import os
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, GoogleGenerativeAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from .config import settings

# --- CONFIGURATION ---
# IMPORTANT: You must get a Google AI API Key for the Gemini model
# 1. Go to https://makersuite.google.com/app/apikey
# 2. Create a new API Key and add it to your .env file as GOOGLE_API_KEY
os.environ["GOOGLE_API_KEY"] = settings.GOOGLE_API_KEY

KNOWLEDGE_BASE_PATH = "knowledge_base/safety_manual.pdf"
VECTOR_STORE_PATH = "vector_store"

# --- PROMPT TEMPLATE FOR THE AGENT ---
prompt_template = """
You are an expert AI Safety Compliance Officer. Your task is to provide a detailed and formal incident report based on a detected violation and context from the official safety manual.

Use the provided context from the safety manual to answer the question at the end. Be formal, specific, and clear. If the context doesn't contain the answer, state that "The information is not available in the provided safety manual."

CONTEXT: {context}

QUESTION: {question}

YOUR FORMAL RESPONSE:
"""

PROMPT = PromptTemplate(
    template=prompt_template, input_variables=["context", "question"]
)


# --- ONE-TIME SETUP: CREATE VECTOR STORE (if it doesn't exist) ---
def setup_vector_store():
    """Creates a FAISS vector store from the safety manual."""
    if os.path.exists(VECTOR_STORE_PATH):
        print("Vector store already exists.")
        return

    print("Creating vector store from knowledge base...")
    loader = PyPDFLoader(KNOWLEDGE_BASE_PATH)
    documents = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    texts = text_splitter.split_documents(documents)

    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    vector_store = FAISS.from_documents(texts, embeddings)
    vector_store.save_local(VECTOR_STORE_PATH)
    print("Vector store created successfully.")


# --- LOAD THE AGENT ---
def load_compliance_agent():
    """Loads the initialized RAG agent."""
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    vector_store = FAISS.load_local(VECTOR_STORE_PATH, embeddings, allow_dangerous_deserialization=True)

    llm = GoogleGenerativeAI(model="gemini-pro", temperature=0.3)

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vector_store.as_retriever(search_kwargs={"k": 2}),
        chain_type_kwargs={"prompt": PROMPT},
        return_source_documents=True
    )
    return qa_chain


# --- MAIN FUNCTION TO GENERATE REPORT ---
def generate_compliance_report(violation_label: str, confidence: float, source: str) -> tuple[str, str]:
    """
    Uses the Gen AI agent to generate a detailed compliance report.
    This function replaces the old `summarize_incident`.
    """
    # First, ensure the vector store is ready
    setup_vector_store()

    # Load the agent
    agent = load_compliance_agent()

    # Create a specific question for the agent
    question = f"""
    A '{violation_label.replace('_', ' ')}' violation was detected with {confidence:.2f} confidence at {source}.
    What is the exact safety protocol for this violation according to the manual, and what is the required immediate action?
    """

    try:
        response = agent({"query": question})
        report_text = response.get("result", "Could not generate report.").strip()

        # For the 'action', we can provide a simplified summary
        action_text = "Refer to the detailed report. Immediately notify supervisor and log the incident."

        return report_text, action_text

    except Exception as e:
        print(f"Error generating report: {e}")
        return "Failed to generate AI compliance report.", "Manual review required."