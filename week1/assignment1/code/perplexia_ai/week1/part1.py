"""Part 1 - Query Understanding implementation.

This implementation focuses on:
- Classify different types of questions
- Format responses based on query type
- Present information professionally
"""

from typing import Dict, List, Optional
from perplexia_ai.core.chat_interface import ChatInterface
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv
from pathlib import Path

class QueryUnderstandingChat(ChatInterface):
    """Week 1 Part 1 implementation focusing on query understanding."""

    def __init__(self):
        self.llm = None
        self.query_classifier_prompt = None
        self.response_prompts = {}
        self.output_parser = StrOutputParser()

    def initialize(self) -> None:
        """Initialize the LLM and prompt templates."""
        
        # Force-load .env from known location
        load_dotenv(dotenv_path=Path.home() / "agentic_ai" / ".env")

        api_key = os.getenv("OPENAI_API_KEY")
        self.llm = ChatOpenAI(api_key=api_key)

        # Classification prompt
        self.query_classifier_prompt = ChatPromptTemplate.from_messages([
            ("system", "Classify the user's question as one of: Factual, Analytical, Comparison, Definition."),
            ("user", "{question}")
        ])

        # Response formatting prompts
        self.response_prompts = {
            "factual": ChatPromptTemplate.from_messages([
                ("system", "Answer the factual question concisely."),
                ("user", "{question}")
            ]),
            "analytical": ChatPromptTemplate.from_messages([
                ("system", "Provide a step-by-step explanation or reasoning."),
                ("user", "{question}")
            ]),
            "comparison": ChatPromptTemplate.from_messages([
                ("system", "Provide a structured comparison using bullet points or a table."),
                ("user", "{question}")
            ]),
            "definition": ChatPromptTemplate.from_messages([
                ("system", "Define the term clearly. Include examples and use cases."),
                ("user", "{question}")
            ])
        }

    def classify_query(self, question: str) -> str:
        """Classify query using the classifier chain."""
        chain = self.query_classifier_prompt | self.llm | self.output_parser
        result = chain.invoke({"question": question})
        return result.strip().lower()

    def process_message(self, message: str, chat_history: Optional[List[Dict[str, str]]] = None) -> str:
        """Classify the query type and generate a formatted response."""
        query_type = self.classify_query(message)
        print(f"🔍 Detected query type: {query_type}")

        # Use default if unknown type
        prompt_template = self.response_prompts.get(query_type, self.response_prompts["factual"])
        response_chain = prompt_template | self.llm | self.output_parser
        return response_chain.invoke({"question": message}).strip()
