from api_client import GPTClient
from config import Config
import json

class StudyAssistant:
    def __init__(self):
        self.client = GPTClient()
    def explain_topic(self, topic, difficulty="beginner", temperature=0.7, context=""):
        """Explain a topic at specified difficulty level"""
        system_prompt = """You are a helpful study assistant. Explain concepts clearly and concisely. 
        Structure your explanations with clear headings and bullet points when helpful."""

        user_prompt = f"""
        Please explain the topic: {topic}

        Difficulty level: {difficulty}
        Additional context: {context if context else "None provided"}

        Please provide:
        1. A clear definition
        2. Key concepts explained simply
        3. Real-world examples if applicable
        4. Common misconceptions to avoid

        Format your response in a way that's easy to study from.
        """

        return self.client.generate_structured_response(
            system_prompt, 
            user_prompt, 
            temperature=temperature  # Use the passed temperature argument
        )

    
    def generate_quiz(self, topic, num_questions=5, question_types=["multiple_choice", "true_false"]):
        """Generate a quiz on a specific topic"""
        system_prompt = """You are a quiz generator. Create educational quizzes that test understanding.
        Always return valid JSON format with questions, options, correct answers, and explanations."""
        
        user_prompt = f"""
        Generate a quiz about: {topic}
        
        Requirements:
        - Number of questions: {num_questions}
        - Question types: {', '.join(question_types)}
        - Include multiple choice and true/false questions
        - Provide clear explanations for each answer
        
        Return the quiz in this exact JSON format:
        {{
            "topic": "topic_name",
            "questions": [
                {{
                    "question": "question text",
                    "type": "multiple_choice",
                    "options": ["A. option1", "B. option2", "C. option3", "D. option4"],
                    "correct_answer": "A",
                    "explanation": "Explanation why this is correct"
                }}
            ]
        }}
        """
        
        response = self.client.generate_structured_response(
            system_prompt,
            user_prompt,
            temperature=0.5  # Balanced for consistency
        )
        
        # Try to parse JSON response
        try:
            return json.loads(response)
        except:
            # Fallback: return as text
            return {"raw_response": response}
    
    def create_flashcards(self, topic, num_cards=10):
        """Generate flashcards for a topic"""
        system_prompt = """You are a flashcard creator. Create concise, effective flashcards for studying."""
        
        user_prompt = f"""
        Create {num_cards} flashcards for the topic: {topic}
        
        Format each flashcard as:
        Front: Question or term
        Back: Answer or definition
        
        Return in this format:
        FLASHCARD 1:
        Front: [question]
        Back: [answer]
        
        FLASHCARD 2:
        Front: [question]
        Back: [answer]
        """
        
        return self.client.generate_structured_response(system_prompt, user_prompt)
    
    def provide_examples(self, topic, context="", num_examples=3):
        """Provide practical examples of a concept"""
        system_prompt = """You are an expert at providing clear, practical examples that illustrate concepts."""
        
        user_prompt = f"""
        Topic: {topic}
        Context: {context}
        
        Please provide {num_examples} clear, practical examples that illustrate this concept.
        For each example, include:
        - A brief description
        - Why it's relevant
        - Key takeaways
        
        Make the examples easy to understand and remember.
        """
        
        return self.client.generate_structured_response(
            system_prompt,
            user_prompt,
            temperature=Config.CREATIVE_TEMPERATURE
        )
    
    def analyze_study_notes(self, notes):
        """Analyze study notes and suggest improvements"""
        system_prompt = """You are a study coach. Analyze study notes and provide constructive feedback."""
        
        user_prompt = f"""
        Please analyze these study notes and provide feedback:
        
        {notes}
        
        Please provide:
        1. Key strengths of the notes
        2. Areas that need more detail or clarification
        3. Suggestions for better organization
        4. Related topics to explore
        """
        
        return self.client.generate_structured_response(system_prompt, user_prompt)