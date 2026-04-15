import json
import os
import time

# ANSI Color Codes for terminal beauty
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def load_questions(filename):
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"{Colors.FAIL}Error: {filename} not found.{Colors.ENDC}")
        return []
    except json.JSONDecodeError:
        print(f"{Colors.FAIL}Error: Failed to decode {filename}.{Colors.ENDC}")
        return []

def display_welcome():
    clear_screen()
    print(f"{Colors.HEADER}{Colors.BOLD}========================================={Colors.ENDC}")
    print(f"{Colors.OKCYAN}{Colors.BOLD}       WELCOME TO THE QUIZ MASTER        {Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}========================================={Colors.ENDC}")
    print(f"\n{Colors.OKBLUE}Test your knowledge and see how much you know!{Colors.ENDC}")
    print(f"{Colors.WARNING}Press Enter to start...{Colors.ENDC}")
    input()

def run_quiz(questions):
    score = 0
    total = len(questions)

    for i, q in enumerate(questions):
        clear_screen()
        print(f"{Colors.OKBLUE}Question {i+1} of {total}{Colors.ENDC}")
        print(f"{Colors.BOLD}{q['question']}{Colors.ENDC}\n")

        for idx, option in enumerate(q['options']):
            print(f"  {idx + 1}. {option}")
        
        print("\n" + "-"*30)
        
        while True:
            try:
                choice = input(f"\n{Colors.OKCYAN}Your answer (1-{len(q['options'])}): {Colors.ENDC}").strip()
                choice_idx = int(choice) - 1
                
                if 0 <= choice_idx < len(q['options']):
                    if choice_idx == q['answer']:
                        print(f"\n{Colors.OKGREEN}✓ Correct! Well done.{Colors.ENDC}")
                        score += 1
                    else:
                        print(f"\n{Colors.FAIL}✗ Incorrect.{Colors.ENDC}")
                        print(f"{Colors.WARNING}The correct answer was: {q['options'][q['answer']]}{Colors.ENDC}")
                    
                    time.sleep(1.5)
                    break
                else:
                    print(f"{Colors.FAIL}Invalid choice. Please pick between 1 and {len(q['options'])}.{Colors.ENDC}")
            except ValueError:
                print(f"{Colors.FAIL}Invalid input. Please enter a number.{Colors.ENDC}")

    return score

def display_results(score, total):
    clear_screen()
    percentage = (score / total) * 100
    
    print(f"{Colors.HEADER}{Colors.BOLD}========================================={Colors.ENDC}")
    print(f"{Colors.OKCYAN}{Colors.BOLD}             QUIZ RESULTS                {Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}========================================={Colors.ENDC}")
    
    print(f"\nFinal Score: {Colors.BOLD}{score}/{total}{Colors.ENDC}")
    print(f"Percentage:  {Colors.BOLD}{percentage:.1f}%{Colors.ENDC}")
    
    print("\n" + "-"*30)
    
    if percentage == 100:
        print(f"\n{Colors.OKGREEN}{Colors.BOLD}PERFECT SCORE! You are a master! 🏆{Colors.ENDC}")
    elif percentage >= 80:
        print(f"\n{Colors.OKGREEN}Excellent effort! You really know your stuff.{Colors.ENDC}")
    elif percentage >= 50:
        print(f"\n{Colors.WARNING}Good job! But there's room for improvement.{Colors.ENDC}")
    else:
        print(f"\n{Colors.FAIL}Keep practicing! Practice makes perfect.{Colors.ENDC}")
    
    print(f"\n{Colors.OKBLUE}Thank you for playing!{Colors.ENDC}")
    print(f"{Colors.WARNING}Press Enter to exit...{Colors.ENDC}")
    input()

if __name__ == "__main__":
    questions = load_questions('quiz_data.json')
    if not questions:
        print("No questions found. Exiting...")
    else:
        display_welcome()
        final_score = run_quiz(questions)
        display_results(final_score, len(questions))
