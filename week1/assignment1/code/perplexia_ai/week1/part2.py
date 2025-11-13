"""Part 2 - Basic Tools implementation.

This implementation focuses on:
- Detect when calculations are needed
- Use calculator for mathematical operations
- Use a datetime tool (optional)
- Format results clearly when no tool is used
"""

from typing import Dict, List, Optional
import os
import re
from pathlib import Path
from dotenv import load_dotenv

from perplexia_ai.core.chat_interface import ChatInterface
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from perplexia_ai.tools.calculator import calculator_tool
from perplexia_ai.tools.datetime import current_datetime  # Optional bonus

class BasicToolsChat(ChatInterface):
    """Week 1 Part 2 implementation adding tool functionality."""

    def __init__(self):
        self.llm = None
        self.output_parser = StrOutputParser()
        self.query_classifier_prompt = None
        self.response_prompts = {}
        self.tool_router_prompt = None
        self.math_extraction_prompt = None

    def initialize(self) -> None:
        load_dotenv(dotenv_path=Path.home() / "agentic_ai" / ".env")
        self.llm = ChatOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

        # Prompt to classify general query type
        self.query_classifier_prompt = ChatPromptTemplate.from_messages([
            ("system", "Classify the user's question as one of: Factual, Analytical, Comparison, Definition."),
            ("user", "{question}")
        ])

        # Prompt to detect if a tool is needed
        self.tool_router_prompt = ChatPromptTemplate.from_messages([
            ("system", "Does this query require a tool?\n"
                       "If yes, classify as one of: calculator, datetime.\n"
                       "Otherwise, respond with: none."),
            ("user", "{question}")
        ])

        # Prompt to extract pure math expression from a natural language query
        self.math_extraction_prompt = ChatPromptTemplate.from_messages([
            ("system", "Convert this user's math question into a valid math expression "
                       "using only numbers and arithmetic operators. Do not include any words."),
            ("user", "{question}")
        ])

        # Prompts for structured responses when no tool is needed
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

    def detect_tool(self, question: str) -> str:
        """Determine if a tool is needed and which one."""
        chain = self.tool_router_prompt | self.llm | self.output_parser
        result = chain.invoke({"question": question}).strip().lower()

        # Normalize LLM outputs to accepted tool names
        if "calculator" in result:
            return "calculator"
        elif "datetime" in result:
            return "datetime"
        else:
            return "none"

    def classify_query(self, question: str) -> str:
        """Determine the type of query for formatting response."""
        chain = self.query_classifier_prompt | self.llm | self.output_parser
        return chain.invoke({"question": question}).strip().lower()

    def process_message(self, message: str, chat_history: Optional[List[Dict[str, str]]] = None) -> str:
        """Handle input using either a tool or formatted response."""
        tool = self.detect_tool(message)
        print(f"🛠️ Tool detected: {tool}")

        if tool == "calculator":
            # Extract clean math expression from LLM
            chain = self.math_extraction_prompt | self.llm | self.output_parser
            raw_expression = chain.invoke({"question": message}).strip()
            print(f"🧮 Raw LLM expression: {raw_expression}")

            # Sanitize: remove $ and unsafe characters
            sanitized_expression = raw_expression.replace("$", "")
            sanitized_expression = re.sub(r"[^0-9\.\+\-\*/\(\)\s]", "", sanitized_expression)
            print(f"✅ Sanitized expression: {sanitized_expression}")

            return calculator_tool.invoke(sanitized_expression)

        elif tool == "datetime":
            return current_datetime.invoke("")

        # Fallback to structured response using query type
        query_type = self.classify_query(message)
        prompt_template = self.response_prompts.get(query_type, self.response_prompts["factual"])
        response_chain = prompt_template | self.llm | self.output_parser
        return response_chain.invoke({"question": message}).strip()
