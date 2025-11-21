
# Study Assistant & Quiz Generator 🤖📚

Powerful AI-powered study assistant using OpenAI's GPT API. Get explanations, quizzes, flashcards, and personalized feedback to supercharge your learning!

---

## Features

- **Topic Explanations**: Clear, level-appropriate explanations
- **Quiz Generation**: Custom quizzes with multiple question types
- **Flashcard Creator**: Efficient study flashcards
- **Practical Examples**: Real-world concept illustrations
- **Study Notes Analysis**: Feedback and improvement suggestions

---

## Quick Start 🚀

### Prerequisites
- Python 3.8+
- OpenAI API key

### Installation
```bash
git clone https://github.com/Aminmoh9/mini_project_study-assistant.git
cd study-assistant
pip install -r requirements.txt
```

### Environment Setup
Create a `.env` file and add your API key:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### Run the Application
```bash
python src/main.py
```

---

## Usage Examples 💻

### Basic Usage
```python
from src.study_assistant import StudyAssistant

assistant = StudyAssistant()
explanation = assistant.explain_topic("machine learning", difficulty="beginner")
print(explanation)

quiz = assistant.generate_quiz("python programming", num_questions=5)
print(quiz)
```

### Jupyter Notebook
See [`notebooks/exploration.ipynb`](notebooks/exploration.ipynb) for interactive experimentation.

---

## Project Structure 🗂️

```text
study-assistant/
├── src/                    # Source code
│   ├── config.py          # Configuration settings
│   ├── api_client.py      # GPT API client
│   ├── study_assistant.py # Main assistant logic
│   └── main.py            # Demo application
├── notebooks/             # Jupyter notebooks
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
└── README.md              # Project documentation
```

---

## API Integration 🔌

- **Model**: GPT-3.5-turbo (configurable)
- **Temperature Control**: Explanations (0.3), creative tasks (0.8)
- **Structured Responses**: JSON formatting for quizzes
- **Error Handling**: Robust API error management

---

## Key Parameters Explored

- **Temperature**: Controls creativity vs consistency
- **Max Tokens**: Manages response length
- **System Prompts**: Guides AI behavior for specific tasks

---

## Results and Findings 📊

### Effective Use Cases
- Complex concept simplification
- Quick quiz generation
- Study material creation
- Personalized learning paths

### Limitations
- Occasional factual inaccuracies
- Token limits for long explanations
- Cost considerations for extensive use

### Best Parameters Found
- Explanations: `temperature=0.3`, `max_tokens=1500`
- Quizzes: `temperature=0.5`, structured JSON prompts
- Creative tasks: `temperature=0.8`, shorter responses

---

## Lessons Learned 🎓

### Technical Insights
- Prompt engineering is crucial: Clear, specific prompts yield better results
- Temperature matters: Lower values for factual content, higher for creativity
- Structured outputs: JSON formatting enables easier data processing

### Project Challenges
- API cost management: Token limits and caching strategies
- Response consistency: System prompts for consistent behavior
- Error handling: Robust fallbacks for API failures

### Ethical Considerations
- Bias awareness: AI may reflect training data biases
- Academic integrity: Tool should supplement, not replace learning
- Data privacy: No personal data stored or shared

---

## Development 👨‍💻

### Running Tests
```bash
pytest tests/
```

### Adding New Features
- Extend `StudyAssistant` class in `src/study_assistant.py`
- Add corresponding tests in `tests/`
- Update documentation in README

### Code Best Practices
- Type hints throughout
- Comprehensive error handling
- Environment variable configuration
- Modular architecture

---

## Contributing 🤝

We welcome contributions! Please see our Contributing Guidelines for details.

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

---

## License 📄

This project is licensed under the MIT License 
---

## Acknowledgments 🙏

- Built with OpenAI's GPT API
- Inspired by educational technology needs
- Thanks to our contributors and testers

---


<p align="center">Built with ❤️ for better learning experiences</p>

---

Part of AI API Exploration Mini Project

