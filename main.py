from fastapi import FastAPI
from models import ChatRequest, ChatResponse
from chat_history import get_history, add_message
from langchain_core.prompts import PromptTemplate

from langchain_community.llms import Ollama

app = FastAPI()

# Initialize LLM (Ollama example)
llm = Ollama(model="phi:latest")

# Create Prompt Template
prompt_template = PromptTemplate(
    input_variables=["history", "user_input"],
    template="""
You are a helpful AI assistant.

Chat History:
{history}

User: {user_input}
Assistant:
"""
)

# -----------------------
# Health Endpoint
# -----------------------
@app.get("/health")
def health():
    return {"status": "API is running"}

# -----------------------
# Chat Endpoint
# -----------------------
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    session_id = request.session_id
    user_input = request.message

    # Get previous history
    history = get_history(session_id)

    # Convert history to string
    history_text = "\n".join(
        [f"{msg['role']}: {msg['content']}" for msg in history]
    )

    # Create final prompt
    final_prompt = prompt_template.format(
        history=history_text,
        user_input=user_input
    )

    # Get response from LLM
    response = llm.invoke(final_prompt)

    # Store messages
    add_message(session_id, "user", user_input)
    add_message(session_id, "assistant", response)

    return ChatResponse(
        session_id=session_id,
        response=response
    )
