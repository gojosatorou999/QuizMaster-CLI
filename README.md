# QuizMaster CLI

A modern, interactive Command-Line Interface (CLI) Quiz Application built with Python. Test your knowledge directly from your terminal with a sleek design and real-time scoring.

## 🚀 Features

- **Interactive Terminal UI**: Colorful and clean output using ANSI escape codes.
- **Dynamic Question Loading**: Questions are loaded from a standard `json` file, making it easy to add or modify content.
- **Real-time Feedback**: Get instant feedback on whether your answer was correct or incorrect.
- **Final Score Calculation**: Detailed summary of your performance at the end of the quiz.
- **Score-based Badges**: Get different encouraging messages based on your performance.

## 📁 Project Structure

```text
QuizMaster-CLI/
├── main.py           # Core logic for the quiz application
├── quiz_data.json    # JSON file containing questions, options, and answers
└── README.md         # Project documentation
```

## 🛠️ How to Run

1. **Prerequisites**: Make sure you have Python installed on your system.
2. **Clone the repo**:
   ```bash
   git clone <repo-url>
   cd QuizMaster-CLI
   ```
3. **Execute the script**:
   ```bash
   python main.py
   ```

## 📝 Adding Your Own Questions

You can easily customize the quiz by editing `quiz_data.json`. Follow this format:

```json
[
    {
        "question": "Your question here?",
        "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
        "answer": 0  // Index of the correct option (0-indexed)
    }
]
```

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).
