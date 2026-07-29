from services.embeddings import EmbeddingService
from services.vectorstore import VectorStoreService
from services.retriever import RetrieverService
from services.llm_service import LLMService
import json
from services.prompts import (
    STUDY_PROMPT,
    TUTOR_PROMPT,
    SUMMARY_PROMPT,
    MINDMAP_PROMPT,
    KEY_CONCEPTS_PROMPT,
    REVISION_NOTES_PROMPT,
    QUIZ_PROMPT,
    FLASHCARD_PROMPT,
    TRUE_FALSE_PROMPT,
    FILL_BLANK_PROMPT,
)

class RAGPipeline:

    def __init__(self):

        self.embedding_model = EmbeddingService.get_embedding_model()

        self.vectorstore = VectorStoreService.load_vectorstore(
            self.embedding_model
        )

        self.retriever = RetrieverService.get_retriever(
            self.vectorstore
        )

        self.llm = LLMService.get_llm()
    
    
    def retrieve(self, question):
        """
        Retrieve relevant documents from the vector database.
        """
        return self.retriever.invoke(question)
    def get_context(self, query):
        """
        Retrieve relevant documents and combine them into a single context string.
        """
        docs = self.retrieve(query)
        return "\n\n".join(doc.page_content for doc in docs)

    def ask(self, question, mode="study"):
        """
        Answer a user's question using Retrieval-Augmented Generation.
        """
        context = self.get_context(question)

        if mode == "study":
            prompt = STUDY_PROMPT
        else:
            prompt = TUTOR_PROMPT

        chain = prompt | self.llm

        response = chain.invoke({
            "context": context,
            "question": question
        })

        return response.content
    def generate_revision(self, revision_type):
        """
         Generate revision material from the uploaded study notes.
        """

        # Retrieve the most relevant study material
        context = self.get_context(
              "Provide all important information from these study notes."
         )

        # Select the appropriate prompt
        if revision_type == "summary":
            prompt = SUMMARY_PROMPT

        elif revision_type == "mindmap":
            prompt = MINDMAP_PROMPT

        elif revision_type == "key_concepts":
            prompt = KEY_CONCEPTS_PROMPT

        elif revision_type == "revision_notes":
            prompt = REVISION_NOTES_PROMPT

        else:
            raise ValueError("Invalid revision type.")

        chain = prompt | self.llm

        response = chain.invoke(
            {
                "context": context
            }
        )

        return response.content
    def generate_quiz(self, difficulty, num_questions):
        """
        Generate an AI quiz from the uploaded study material.
        """

        context = self.get_context(
            "Generate practice quiz from these study notes."
        )

        chain = QUIZ_PROMPT | self.llm

        response = chain.invoke(
            {
                "context": context,
                "difficulty": difficulty,
                "num_questions": num_questions,
            }
        )

        response_text = response.content.strip()

        if response_text.startswith("```json"):
            response_text = response_text.replace("```json", "", 1)

        if response_text.startswith("```"):
            response_text = response_text.replace("```", "", 1)

        if response_text.endswith("```"):
            response_text = response_text[:-3]

        response_text = response_text.strip()

        try:
            return json.loads(response_text)

        except json.JSONDecodeError:
            return []
    def generate_flashcards(self, difficulty, num_cards):
        """
        Generate AI flashcards from the uploaded study material.
        """

        context = self.get_context(
            "Generate flashcards from these study notes."
        )

        chain = FLASHCARD_PROMPT | self.llm

        response = chain.invoke(
            {
                "context": context,
                "difficulty": difficulty,
                "num_cards": num_cards,
            }
        )

        response_text = response.content.strip()

        # Remove Markdown code fences if present
        if response_text.startswith("```json"):
            response_text = response_text.replace("```json", "", 1)

        if response_text.startswith("```"):
            response_text = response_text.replace("```", "", 1)

        if response_text.endswith("```"):
            response_text = response_text[:-3]

        response_text = response_text.strip()

        try:
            return json.loads(response_text)

        except json.JSONDecodeError:
            return []
        
  
    def generate_true_false(
        self,
        difficulty="Easy",
        num_questions=5
    ):
        """
        Generate True/False questions from the uploaded study material.
        """

        context = self.get_context(
            "Generate True/False questions from these study notes."
        )

        chain = TRUE_FALSE_PROMPT | self.llm

        response = chain.invoke(
            {
                "context": context,
                "difficulty": difficulty,
                "num_questions": num_questions,
            }
        )

        response_text = response.content.strip()

        # Remove Markdown code fences if present
        if response_text.startswith("```json"):
            response_text = response_text.replace("```json", "", 1)

        if response_text.startswith("```"):
            response_text = response_text.replace("```", "", 1)

        if response_text.endswith("```"):
            response_text = response_text[:-3]

        response_text = response_text.strip()

        try:
            return json.loads(response_text)

        except json.JSONDecodeError:
            return []
        
    def generate_fill_blank(
        self,
        difficulty="Easy",
        num_questions=5
    ):
        """
        Generate Fill in the Blank questions from the uploaded study material.
        """

        context = self.get_context(
            "Generate fill in the blank questions from these study notes."
        )

        chain = FILL_BLANK_PROMPT | self.llm

        response = chain.invoke(
            {
                "context": context,
                "difficulty": difficulty,
                "num_questions": num_questions,
            }
        )

        response_text = response.content.strip()

        # Remove Markdown code fences if present
        if response_text.startswith("```json"):
            response_text = response_text.replace("```json", "", 1)

        if response_text.startswith("```"):
            response_text = response_text.replace("```", "", 1)

        if response_text.endswith("```"):
            response_text = response_text[:-3]

        response_text = response_text.strip()

        try:
            return json.loads(response_text)

        except json.JSONDecodeError:
            return []