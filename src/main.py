from study_assistant import StudyAssistant

def main():
    assistant = StudyAssistant()
    
    print("🤖 Study Assistant & Quiz Generator")
    print("=" * 40)
    
    while True:
        print("\nWhat would you like to do?")
        print("1. Explain a topic")
        print("2. Generate a quiz")
        print("3. Create flashcards")
        print("4. Get examples")
        print("5. Analyze study notes")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == "1":
            topic = input("Enter the topic to explain: ")
            difficulty = input("Enter difficulty (beginner/intermediate/advanced) [beginner]: ") or "beginner"
            context = input("Any specific context? [optional]: ")
            
            print(f"\n📚 Explaining '{topic}' at {difficulty} level...")
            explanation = assistant.explain_topic(topic, difficulty, context)
            print(f"\n{explanation}")
            
        elif choice == "2":
            topic = input("Enter quiz topic: ")
            num_questions = input("Number of questions [5]: ") or "5"
            
            print(f"\n🎯 Generating {num_questions} questions about '{topic}'...")
            quiz = assistant.generate_quiz(topic, int(num_questions))
            
            if isinstance(quiz, dict) and 'questions' in quiz:
                print(f"\n📝 Quiz: {quiz.get('topic', topic)}")
                print("=" * 50)
                
                for i, q in enumerate(quiz['questions'], 1):
                    print(f"\nQ{i}: {q['question']}")
                    if 'options' in q:
                        for opt in q['options']:
                            print(f"   {opt}")
                    print(f"Answer: {q['correct_answer']}")
                    print(f"Explanation: {q['explanation']}")
            else:
                print(quiz)
                
        elif choice == "3":
            topic = input("Enter topic for flashcards: ")
            num_cards = input("Number of flashcards [10]: ") or "10"
            
            print(f"\n📇 Creating {num_cards} flashcards about '{topic}'...")
            flashcards = assistant.create_flashcards(topic, int(num_cards))
            print(f"\n{flashcards}")
            
        elif choice == "4":
            topic = input("Enter topic for examples: ")
            context = input("Any specific context? [optional]: ")
            num_examples = input("Number of examples [3]: ") or "3"
            
            print(f"\n💡 Generating {num_examples} examples for '{topic}'...")
            examples = assistant.provide_examples(topic, context, int(num_examples))
            print(f"\n{examples}")
            
        elif choice == "5":
            print("Paste your study notes (press Ctrl+D when finished):")
            notes = []
            try:
                while True:
                    line = input()
                    notes.append(line)
            except EOFError:
                pass
            notes_text = "\n".join(notes)
            
            print("\n🔍 Analyzing your notes...")
            analysis = assistant.analyze_study_notes(notes_text)
            print(f"\n{analysis}")
            
        elif choice == "6":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()