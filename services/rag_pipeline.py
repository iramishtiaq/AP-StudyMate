from services.embeddings import EmbeddingService
from services.vectorstore import VectorStoreService
from services.retriever import RetrieverService
from services.llm_service import LLMService
import json
import time
import math
from langchain_core.documents import Document
from services.logger import log_request
import re
from services.content_router import  detect_content_type
from services.prompt_factory import get_prompt
from services.practice_factory import get_practice_prompt
from services.prompts import (
    STUDY_PROMPT,
    TUTOR_PROMPT,
    SUMMARY_PROMPT,
    KEY_CONCEPTS_PROMPT,
    REVISION_NOTES_PROMPT,
    QUIZ_PROMPT,
    FLASHCARD_PROMPT,
    TRUE_FALSE_PROMPT,
    FILL_BLANK_PROMPT,
    QUERY_REWRITE_PROMPT,
    MINDMAP_STRUCTURE_PROMPT,

)
MIN_CONFIDENCE_SCORE = 0.35
INPUT_PRICE = 0.15 / 1_000_000
OUTPUT_PRICE = 0.60 / 1_000_000
DEBUG = False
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
    def apply_keyword_bonus(self, query, results, bonus=0.15):
        """
        Give a small score bonus when query words
        appear directly inside the retrieved chunk.
        """

        query_terms = {
            term.lower()
            for term in re.findall(r"\b[a-zA-Z]+\b", query)
            if len(term) > 2
        }

        reranked_results = []

        for doc, score in results:
            content = doc.page_content.lower()

            matched_terms = [
                term
                for term in query_terms
                if term in content
            ]

            adjusted_score = score

            if query_terms and matched_terms:
                match_ratio = len(matched_terms) / len(query_terms)
                adjusted_score += bonus * match_ratio

            reranked_results.append(
                (doc, adjusted_score)
            )

        return sorted(
            reranked_results,
            key=lambda item: item[1],
            reverse=True
        )
    def detect_query_content_type(self, question):
        """
        Infer which chunk content type should be preferred for a query.

        Returns one of:
        - code
        - numeric_example
        - formula
        - text
        """

        question_lower = question.lower()

        code_terms = [
            "code",
            "java",
            "method",
            "function",
            "class",
            "loop",
            "recursive call",
            "base case",
            "implementation",
            "program",
            "syntax",
        ]

        numeric_example_terms = [
            "example",
            "worked example",
            "step by step",
            "walk through",
            "trace",
            "iteration",
            "pass",
            "swap",
            "show the steps",
            "how does it work with",
        ]

        formula_terms = [
            "formula",
            "equation",
            "calculate",
            "calculation",
            "complexity",
            "big o",
            "time complexity",
            "space complexity",
            "percentage",
        ]

        if any(term in question_lower for term in code_terms):
            return "code"

        if any(term in question_lower for term in numeric_example_terms):
            return "numeric_example"

        if any(term in question_lower for term in formula_terms):
            return "formula"

        return "text"
    def cosine_similarity(self, vector_a, vector_b):
        """
        Return cosine similarity between two embedding vectors.
        A score near 1 means the vectors are very similar.
        """
        dot_product = sum(
            a * b for a, b in zip(vector_a, vector_b)
        )

        magnitude_a = math.sqrt(
            sum(a * a for a in vector_a)
        )

        magnitude_b = math.sqrt(
            sum(b * b for b in vector_b)
        )

        if magnitude_a == 0 or magnitude_b == 0:
            return 0.0

        return dot_product / (magnitude_a * magnitude_b)
    
    def extract_topic_terms(self, text):
        """
        Extract meaningful topic words for cache validation.

        Removes common question words and generic instructional terms.
        """
        stop_words = {
            "what",
            "when",
            "where",
            "which",
            "this",
            "that",
            "does",
            "have",
            "with",
            "from",
            "into",
            "main",
            "explain",
            "definition",
            "requirement",
            "requirements",
            "example",
            "examples",
            "work",
            "works",
            "more",
            "simply",
        }

        words = re.findall(
            r"\b[a-zA-Z]+\b",
            text.lower()
        )

        return {
            word
            for word in words
            if len(word) > 2 and word not in stop_words
        }
    def is_same_topic(
        self,
        cached_topic,
        rewritten_query,
        similarity_threshold=0.72,
    ):
        """
        Check whether a query belongs to the cached conversation topic.

        Requires both meaningful shared terms and sufficient
        embedding similarity before reusing cached retrieval context.
        """

        if not cached_topic or not rewritten_query:
            return False

        cached_terms = self.extract_topic_terms(cached_topic)
        query_terms = self.extract_topic_terms(rewritten_query)

        shared_terms = cached_terms.intersection(query_terms)

        # Prevent related but different concepts from sharing the cache.
        if not shared_terms:
            #print("Topic check: no meaningful shared terms")
            return False

        cached_embedding = self.embedding_model.embed_query(
            cached_topic
        )

        query_embedding = self.embedding_model.embed_query(
            rewritten_query
        )

        similarity = self.cosine_similarity(
            cached_embedding,
            query_embedding,
        )
        if DEBUG:
            print(
                f"Topic similarity: {similarity:.3f} | "
                f"Shared terms: {shared_terms}"
            )

        return similarity >= similarity_threshold
    def rewrite_query(self, question, chat_history=None):
        """
        Rewrite ambiguous follow-up questions into standalone queries.
        Clear standalone questions are returned unchanged.
        """

        clean_question = question.strip()

        if not chat_history:
            return clean_question

        follow_up_phrases = {
            "any example",
            "example",
            "another example",
            "explain more",
            "tell me more",
            "how does it work",
            "what about it",
            "show me",
            "why",
            "how",
            "code example",
            "what is its complexity",
            "compare them",
            "what about that",
        }

        normalized_question = clean_question.lower()

        reference_words = {
            "it",
            "its",
            "that",
            "this",
            "they",
            "them",
            "their",
            "those",
            "these",
        }

        question_words = set(
            normalized_question.replace("?", "").split()
        )

        contains_reference = bool(
            reference_words.intersection(question_words)
        )

        is_follow_up = (
            normalized_question in follow_up_phrases
            or normalized_question.startswith("what about")
            or normalized_question.startswith("can you explain")
            or normalized_question.startswith("show an example")
            or "give me an example" in normalized_question
            or "show me an example" in normalized_question
            or contains_reference
            or (
                len(clean_question.split()) <= 2
                and normalized_question in {
                    "example",
                    "why",
                    "how",
                    "more",
                    "code",
                    "complexity",
                }
            )
        )

        if not is_follow_up:
            return clean_question

        formatted_history = "\n".join(
            f"{message['role']}: {message['content']}"
            for message in chat_history
            if message.get("content")
        )

        chain = QUERY_REWRITE_PROMPT | self.llm

        try:
            response = chain.invoke({
                "chat_history": formatted_history,
                "question": clean_question,
            })

            rewritten_query = response.content.strip()

            return rewritten_query or clean_question

        except Exception as error:
            #print(f"Query rewriting failed: {error}")
            return clean_question
    

    def expand_pptx_neighbors(self, docs, max_seed_slides=2, window=2):
        """
        Expand only the highest-ranked PowerPoint results with nearby slides.
        Keep PDF documents unchanged.
        """

        expanded_docs = {}
        pptx_seed_count = 0

        # Keep all original retrieved documents
        for doc in docs:
            source = doc.metadata.get("source", "")
            page = doc.metadata.get("page")

            key = (source, page, doc.page_content)
            expanded_docs[key] = doc

        # docs are already ordered by relevance
        for doc in docs:
            source = doc.metadata.get("source", "")
            page = doc.metadata.get("page")

            if not source.lower().endswith(".pptx"):
                continue

            if not isinstance(page, int):
                continue

            if pptx_seed_count >= max_seed_slides:
                break

            pptx_seed_count += 1

            start_page = max(1, page - window)
            end_page = page + window

            for slide_number in range(start_page, end_page + 1):
                result = self.vectorstore.get(
                    where={
                        "$and": [
                            {"source": {"$eq": source}},
                            {"page": {"$eq": slide_number}},
                        ]
                    },
                    include=["documents", "metadatas"],
                )

                documents = result.get("documents", [])
                metadatas = result.get("metadatas", [])

                for content, metadata in zip(documents, metadatas):
                    if not content:
                        continue

                    neighbor_doc = Document(
                        page_content=content,
                        metadata=metadata,
                    )

                    key = (
                        metadata.get("source", ""),
                        metadata.get("page"),
                        content,
                    )

                    expanded_docs[key] = neighbor_doc

        return list(expanded_docs.values())
    def retrieve_balanced(self, question, pdf_k=1, pptx_k=4):
        """
        Retrieve a balanced mix of PDF and PowerPoint chunks.
        """

        results = self.vectorstore.similarity_search_with_relevance_scores(
            question,
            k=30
        )
        preferred_content_type = self.detect_query_content_type(question)

        reranked_results = []

        for doc, score in results:

            adjusted_score = score

            if (
                doc.metadata.get("content_type")
                == preferred_content_type
            ):
                adjusted_score += 0.08

            reranked_results.append(
                (doc, adjusted_score)
            )

        reranked_results.sort(
            key=lambda x: x[1],
            reverse=True,
        )

        results = reranked_results
        if DEBUG:
            print("\nTop retrieved chunks:")

            for doc, score in results[:10]:
                print(
                    f"{score:.3f}",
                    doc.metadata.get("page"),
                    doc.metadata.get("content_type"),
                    doc.page_content[:80].replace("\n", " ")
                )
        results = self.apply_keyword_bonus(
            question,
            results
        )
        original_best_score = max(
            score for _, score in results
        ) if results else 0.0

        
        pdf_results = []
        pptx_results = []
        other_results = []

        for doc, score in results:
            source = doc.metadata.get("source", "").lower()

            if source.endswith(".pdf"):
                pdf_results.append((doc, score))

            elif source.endswith(".pptx"):
                pptx_results.append((doc, score))

            else:
                other_results.append((doc, score))
        if DEBUG:        
            print("\nPDF candidates before filtering:")

            if not pdf_results:
                print("No PDF results found in initial top 30.")
            else:
                for doc, score in pdf_results:
                    print(
                        f"{score:.3f} | "
                        f"{doc.metadata.get('source')} | "
                        f"Page: {doc.metadata.get('page')} | "
                        f"{doc.page_content[:200]}"
                    )
        # Filter by relevance
        pdf_results = [
            result for result in pdf_results
            if result[1] >= 0.30
        ]

        pptx_results = [
            result for result in pptx_results
            if result[1] >= 0.40
        ]
        other_results = [
            result for result in other_results
            if result[1] >= 0.40
        ]
        
        # Use more chunks when the knowledge base contains only one file type.
        if pdf_results and not pptx_results:
            selected_results = pdf_results[:6]

        elif pptx_results and not pdf_results:
            selected_results = pptx_results[:6]

        else:
            selected_results = (
                pdf_results[:pdf_k]
                + pptx_results[:pptx_k]
                + other_results[:1]
            )
        selected_results.sort(
            key=lambda item: item[1],
            reverse=True
        )

        docs = [doc for doc, _ in selected_results]
        scores = [score for _, score in selected_results]
        if DEBUG:
            print("\nBalanced retrieved sources:")
            for doc, score in selected_results:
                print(
                    f"{score:.3f} | "
                    f"{doc.metadata.get('source')} | "
                    f"Page/slide: {doc.metadata.get('page')}"
                )

        return docs, scores, original_best_score
    
    def get_context(self, question):
        """
        Retrieve context and calculate retrieval confidence.
        """

        docs, scores, original_best_score = self.retrieve_balanced(question)

        # Separate PDFs and PowerPoint slides
        pdf_docs = [
            doc
            for doc in docs
            if doc.metadata.get("source", "").lower().endswith(".pdf")
        ]

        pptx_docs = [
            doc
            for doc in docs
            if doc.metadata.get("source", "").lower().endswith(".pptx")
        ]

        # Only expand the strongest PPTX slide
        docs_for_expansion = pdf_docs + pptx_docs[:2]

        # Expand neighbouring PPTX slides
        context_docs = self.expand_pptx_neighbors(
            docs_for_expansion,
            max_seed_slides=2,
            window=2
        )

        context = "\n\n".join(
            (
                f"[Source: {doc.metadata.get('source', 'Unknown')}, "
                f"Slide: {doc.metadata.get('page', 'Unknown')}]\n"
                f"{doc.page_content}"
            )
            for doc in context_docs
        )

        best_score = original_best_score

        if best_score >= 0.55:
            confidence = "High"
        elif best_score >= 0.35:
            confidence = "Medium"
        else:
            confidence = "Low"

        return context, context_docs, confidence, best_score
    def get_mindmap_context(self, k=12):
        """
        Retrieve a coherent set of concept-focused chunks for mind maps.

        Prioritizes definitions, algorithms, categories, and relationships
        while avoiding unrelated project-planning and activity instructions.
        """

        query = (
            "main topic key concepts definitions categories relationships "
            "searching algorithms sorting algorithms algorithm efficiency"
        )

        results = self.vectorstore.similarity_search_with_relevance_scores(
            query,
            k=k,
        )

        if not results:
            return ""

        excluded_phrases = {
            "project planning",
            "project backlog",
            "project board",
            "peer feedback",
            "project development",
            "navigate to",
            "complete the activity",
            "activity guide",
            "warm up",
            "do this",
            "implement ",
            "discussion:",
            "discuss:",
        }

        filtered_docs = []

        for doc, score in results:
            content_lower = doc.page_content.lower()

            if any(
                phrase in content_lower
                for phrase in excluded_phrases
            ):
                continue

            filtered_docs.append(doc)

        # Keep the strongest coherent seed slides.
        seed_docs = filtered_docs[:6]

        context_docs = self.expand_pptx_neighbors(
            seed_docs,
            max_seed_slides=4,
            window=1,
        )

        # Remove duplicated neighboring chunks while preserving order.
        unique_docs = []
        seen = set()

        for doc in context_docs:
            key = (
                doc.metadata.get("source"),
                doc.metadata.get("page"),
                doc.page_content,
            )

            if key not in seen:
                seen.add(key)
                unique_docs.append(doc)

        context = "\n\n".join(
            (
                f"[Source: {doc.metadata.get('source', 'Unknown')}, "
                f"Page/Slide: {doc.metadata.get('page', 'Unknown')}]\n"
                f"{doc.page_content}"
            )
            for doc in unique_docs
            if doc.page_content.strip()
        )
    
        return context

    def get_generation_context(self, k=15):
        """
        Retrieve broad study material for quizzes, flashcards,
        true/false, fill-in-the-blank, and revision activities.

        This method intentionally avoids strict relevance thresholds
        because generation features need broad coverage of the notes.
        """

        results = self.vectorstore.similarity_search_with_relevance_scores(
            "important concepts definitions algorithms examples code",
            k=k,
        )

        if not results:
            return ""

        docs = [doc for doc, _ in results]

        pdf_docs = [
            doc
            for doc in docs
            if doc.metadata.get("source", "").lower().endswith(".pdf")
        ]

        pptx_docs = [
            doc
            for doc in docs
            if doc.metadata.get("source", "").lower().endswith(".pptx")
        ]

        other_docs = [
            doc
            for doc in docs
            if not doc.metadata.get("source", "").lower().endswith(
                (".pdf", ".pptx")
            )
        ]

        docs_for_expansion = (
            pdf_docs[:4]
            + pptx_docs[:4]
            + other_docs[:2]
        )

        context_docs = self.expand_pptx_neighbors(
            docs_for_expansion,
            max_seed_slides=4,
            window=1,
        )

        context = "\n\n".join(
            (
                f"[Source: {doc.metadata.get('source', 'Unknown')}, "
                f"Page/Slide: {doc.metadata.get('page', 'Unknown')}]\n"
                f"{doc.page_content}"
            )
            for doc in context_docs
            if doc.page_content.strip()
        )
        

        return context
    def generate_summary(self):
        """
        Generate a study summary from the uploaded material.
        """

        return self.generate_revision("summary")
    def generate_key_concepts(self):
        """
        Generate key concepts from the uploaded study material.
        """

        return self.generate_revision("key_concepts")
    @staticmethod
    def sanitize_mindmap_label(value):
        """
        Convert generated labels into Mermaid-safe text.
        """

        label = str(value).strip()

        replacements = {
            "\n": " ",
            "\r": " ",
            ":": " -",
            "(": "",
            ")": "",
            "[": "",
            "]": "",
            "{": "",
            "}": "",
            '"': "",
            ";": "",
        }

        for old, new in replacements.items():
            label = label.replace(old, new)

        return " ".join(label.split())
    def generate_mindmap(self):
        """
        Generate a structured Mermaid mind map from uploaded study material.
        """

        context = self.get_mindmap_context()

        if not context.strip():
            return (
                "mindmap\n"
                "  root((No study material available))"
            )

        chain = MINDMAP_STRUCTURE_PROMPT | self.llm

        response = chain.invoke({
            "context": context,
        })

        if DEBUG:
            print("=" * 80)
            print("RAW MIND MAP RESPONSE")
            print(response.content)
            print("=" * 80)

        data = self.parse_json_response(response)

        if DEBUG:
            print("\n========== PARSED JSON ==========")
            print(data)
            print(type(data))
            print("=================================\n")

        if not data or not isinstance(data, dict):
            return (
                "mindmap\n"
                "  root((Unable to generate mind map))"
            )

        topic = self.sanitize_mindmap_label(
            data.get("topic", "Study Topic")
        )

        groups = data.get("groups", [])

        lines = [
            "mindmap",
            f"  root(({topic}))",
        ]

        for group in groups:
            if not isinstance(group, dict):
                continue

            group_name = self.sanitize_mindmap_label(
                group.get("name", "Key Concepts")
            )

            if not group_name:
                continue

            lines.append(f"    {group_name}")

            concepts = group.get("concepts", [])

            if not isinstance(concepts, list):
                continue

            for concept in concepts:
                concept_text = self.sanitize_mindmap_label(concept)

                if concept_text:
                    lines.append(f"      {concept_text}")

        mermaid_code = "\n".join(lines)

        if DEBUG:
            print("\n========== GENERATED MERMAID ==========")
            print(mermaid_code)
            print("=======================================\n")

        return mermaid_code
    def generate_revision_notes(self):
        """
        Generate revision notes from the uploaded study material.
        """

        return self.generate_revision("revision_notes")
    
    def generate_activity(
        self,
        activity,
        difficulty=None,
        num_questions=None,
     ):
        """
        Shared generation pipeline for quizzes, flashcards,
        true/false, fill-in-the-blank, and revision activities.
        """

        context = self.get_generation_context()

        if not context.strip():
            if activity in {
                "quiz",
                "flashcards",
                "true_false",
                "fill_blank",
            }:
                return None

            return (
                "No study material could be retrieved. "
                "Please upload or rebuild the knowledge base."
            )

        prompt = get_practice_prompt(activity)
        if DEBUG:
            print("=" * 60)
            print("ACTIVITY:", activity)
            print("PROMPT TYPE:", type(prompt))
        chain = prompt | self.llm

        inputs = {
            "context": context,
        }

        if difficulty is not None:
            inputs["difficulty"] = difficulty

        if num_questions is not None:
            inputs["num_questions"] = num_questions
            inputs["num_cards"] = num_questions

        response = chain.invoke(inputs)

        return response
    def generate_revision(self, activity):
        """
        Generate revision material from the uploaded study material.
        """

        response = self.generate_activity(
            activity=activity,
        )

        if response is None:
            return (
                "No study material could be retrieved. "
                "Please upload or rebuild the knowledge base."
            )

        return response.content.strip()
    def parse_json_response(self, response):
        """
        Clean and parse JSON returned by the LLM.
        """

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

        except json.JSONDecodeError as error:
            print(f"JSON parsing failed: {error}")
            print("\nRaw LLM response:\n")
            print(response_text)
            return None
    def ask(
            self,
            question,
            mode="study",
            chat_history=None,
            conversation_cache=None,
     ):
        """
        Answer a user's question using Retrieval-Augmented Generation.
        """
        rewritten_query = self.rewrite_query(
            question=question,
            chat_history=chat_history
        )

        retrieval_query = (
            f"{rewritten_query} "
            "definition explanation requirements steps example"
        )
        if DEBUG:
            print(f"Original question: {question}")
            print(f"Rewritten query: {rewritten_query}")
            print(f"Retrieval query: {retrieval_query}")
        use_cached_context = (
            conversation_cache is not None
            and conversation_cache.has_data()
            and chat_history
            and self.is_same_topic(
                conversation_cache.topic,
                rewritten_query,
            )
        )
        if use_cached_context:
            #print(f"Conversation cache hit: {conversation_cache.topic}")
            
            context = conversation_cache.context
            docs = conversation_cache.docs
            confidence = conversation_cache.confidence
            best_score = conversation_cache.best_score

        else:
            #print("Conversation cache miss")

            context, docs, confidence, best_score = self.get_context(
                retrieval_query
            )
            if conversation_cache is not None and docs:
                conversation_cache.topic = rewritten_query
                conversation_cache.query = rewritten_query
                conversation_cache.context = context
                conversation_cache.docs = docs
                conversation_cache.confidence = confidence
                conversation_cache.best_score = best_score
        if not docs:
            log_request(
                question=question,
                mode=mode,
                latency=0,
                prompt_tokens=0,
                completion_tokens=0,
                total_tokens=0,
                estimated_cost=0,
                confidence="Low",
                guardrail_triggered=True,
            )

            return {
                "answer": "",
                "warning": (
                    "❌ I couldn't find any relevant information in your uploaded "
                    "study materials.\n\n"
                    "Try asking a question related to the uploaded documents or "
                    "upload more relevant notes."
                ),
                "sources": [],
                "confidence": "Low",
                "score": 0,
                "guardrail_triggered": True,
                "rewritten_query": rewritten_query,
                "content_type": None,
            }
        content_type = detect_content_type(context)
        
        if best_score < MIN_CONFIDENCE_SCORE:
            log_request(
                question=question,
                mode=mode,
                latency=0,
                prompt_tokens=0,
                completion_tokens=0,
                total_tokens=0,
                estimated_cost=0,
                confidence=confidence,
                guardrail_triggered=True,
            )

            return {
                "answer": "",
                "warning": (
                    "I couldn't find enough relevant information in your uploaded "
                    "study materials to answer this question confidently.\n\n"
                    "Try rephrasing your question or ask something that is covered "
                    "in your uploaded notes."
                ),
                "sources": docs,
                "confidence": confidence,
                "score": best_score,
                "guardrail_triggered": True,
                "rewritten_query": rewritten_query,
                "content_type": None,
            }

        prompt = get_prompt(mode, content_type)

        chain = prompt | self.llm

        start_time = time.time()
        response = chain.invoke({
            "context": context,
            "question": rewritten_query,
            "original_question": question,
        })

        latency = time.time() - start_time

        usage = response.response_metadata.get("token_usage", {})

        prompt_tokens = usage.get("prompt_tokens", 0)
        completion_tokens = usage.get("completion_tokens", 0)
        total_tokens = usage.get("total_tokens", 0)

        estimated_cost = (
            prompt_tokens * INPUT_PRICE
            + completion_tokens * OUTPUT_PRICE
        )

        log_request(
            question=question,
            mode=mode,
            latency=latency,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
            estimated_cost=estimated_cost,
            confidence=confidence,
            guardrail_triggered=False,
        )

        return {
            "answer": response.content,
            "warning": "",
            "sources": docs,
            "confidence": confidence,
            "score": best_score,
            "guardrail_triggered": False,
            "rewritten_query": rewritten_query,
            "content_type": content_type.value,
        }
   
    def generate_quiz(self, difficulty, num_questions):
        """
        Generate an AI quiz from the uploaded study material.
        """

        response = self.generate_activity(
            activity="quiz",
            difficulty=difficulty,
            num_questions=num_questions,
        )

        if response is None:
            return []

        return self.parse_json_response(response)
    
    def generate_flashcards(self, difficulty, num_cards):
        """
        Generate AI flashcards from the uploaded study material.
        """

        response = self.generate_activity(
            activity="flashcards",
            difficulty=difficulty,
            num_questions=num_cards,
        )

        if response is None:
            return []

        return self.parse_json_response(response)
    
    def generate_true_false(
        self,
        difficulty="Easy",
        num_questions=5,
    ):
        """
        Generate True/False questions from the uploaded study material.
        """

        response = self.generate_activity(
            activity="true_false",
            difficulty=difficulty,
            num_questions=num_questions,
        )

        if response is None:
            return []

        return self.parse_json_response(response)
    def generate_fill_blank(
        self,
        difficulty="Easy",
        num_questions=5,
    ):
        """
        Generate fill-in-the-blank questions from uploaded study material.
        """

        response = self.generate_activity(
            activity="fill_blank",
            difficulty=difficulty,
            num_questions=num_questions,
        )

        if response is None:
            return []

        return self.parse_json_response(response)