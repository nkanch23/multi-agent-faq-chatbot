import json
import re
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import Path
from typing import List, Optional


DATA_FILE = Path(__file__).with_name("data.json")


@dataclass
class FAQEntry:
    question: str
    answer: str
    tags: List[str]


class KnowledgeBase:
    def __init__(self, data_file: Path) -> None:
        self.entries = self._load_entries(data_file)

    @staticmethod
    def _load_entries(data_file: Path) -> List[FAQEntry]:
        with open(data_file, "r", encoding="utf-8") as file:
            raw_entries = json.load(file)

        entries: List[FAQEntry] = []
        for item in raw_entries:
            entries.append(
                FAQEntry(
                    question=item["question"],
                    answer=item["answer"],
                    tags=item.get("tags", []),
                )
            )
        return entries

    def search(self, query: str) -> Optional[FAQEntry]:
        query_tokens = set(_normalize(query).split())
        best_entry: Optional[FAQEntry] = None
        best_score = 0.0

        for entry in self.entries:
            question_text = _normalize(entry.question)
            tag_text = " ".join(entry.tags)
            combined_text = f"{question_text} {tag_text}".strip()

            ratio = SequenceMatcher(None, _normalize(query), combined_text).ratio()
            keyword_overlap = len(query_tokens.intersection(set(combined_text.split())))
            score = ratio + (0.08 * keyword_overlap)

            if score > best_score:
                best_score = score
                best_entry = entry

        return best_entry if best_score >= 0.42 else None


def _normalize(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text


class ClassifierAgent:
    GREETINGS = {"hi", "hello", "hey", "good morning", "good evening"}
    HELP_WORDS = {"help", "options", "menu"}
    EXIT_WORDS = {"exit", "quit", "bye"}

    def classify(self, user_input: str) -> str:
        cleaned = _normalize(user_input)

        if cleaned in self.EXIT_WORDS:
            return "exit"

        if cleaned in self.GREETINGS:
            return "greeting"

        if any(word in cleaned.split() for word in self.HELP_WORDS):
            return "help"

        return "faq"


class RouterAgent:
    def route(self, intent: str) -> str:
        if intent == "greeting":
            return "greeting_handler"
        if intent == "help":
            return "help_handler"
        if intent == "exit":
            return "exit_handler"
        return "faq_handler"


class ResponseAgent:
    def __init__(self, knowledge_base: KnowledgeBase) -> None:
        self.knowledge_base = knowledge_base

    def respond(self, route: str, user_input: str) -> str:
        if route == "greeting_handler":
            return (
                "Hello! I can answer questions from the approved FAQ knowledge base. "
                "Try asking about services, hours, support, eligibility, or appointments."
            )

        if route == "help_handler":
            return (
                "You can ask things like: 'What services do you offer?', "
                "'How can I contact support?', 'Who is eligible?', or 'What are your hours?'"
            )

        if route == "exit_handler":
            return "Thanks for using the chatbot. Goodbye!"

        result = self.knowledge_base.search(user_input)
        if result is None:
            return "I could not find a reliable answer in the approved FAQ knowledge base."
        return result.answer


class MultiAgentFAQChatbot:
    def __init__(self) -> None:
        knowledge_base = KnowledgeBase(DATA_FILE)
        self.classifier = ClassifierAgent()
        self.router = RouterAgent()
        self.responder = ResponseAgent(knowledge_base)

    def handle_query(self, user_input: str) -> str:
        intent = self.classifier.classify(user_input)
        route = self.router.route(intent)
        return self.responder.respond(route, user_input)


def main() -> None:
    bot = MultiAgentFAQChatbot()
    print("Welcome to the Multi-Agent FAQ Chatbot.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            print("Bot: Please enter a question.")
            continue

        response = bot.handle_query(user_input)
        print(f"Bot: {response}")

        if _normalize(user_input) in ClassifierAgent.EXIT_WORDS:
            break


if __name__ == "__main__":
    main()
