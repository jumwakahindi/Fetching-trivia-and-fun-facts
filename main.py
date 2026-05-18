import requests
import random
import html
API_URL="https://opentdb.com/api.php?amount=10&category=9&type=multiple"
#get the questions
def get_questions():
    #get a response from the url
    response=requests.get(API_URL)
    if response.status_code==200:
        data=response.json()
        if data['response_code']==0 and data['results']:
            return data['results']
    #request unsuccessful
    return None
def run_quiz():
    questions=get_questions()
    if not questions:
        print("No questions were retrieved")
        return
    score=0
    #welcome statement
    print("Welcome to the trivia application\n")
    #display each question and an answer
    for i,q in enumerate(questions,1):
        #prepare the options
        question=html.unescape(q['question'])
        correct_answer=html.unescape(q['correct_answer'])
        incorrect_options=[html.unescape(a) for a in q ['incorrect_answers']]+[correct_answer]
        random.shuffle(incorrect_options)
        #display the questions
        print(f"\nQ{i}:{question}")
        for j,opt in enumerate(incorrect_options,1):
            print(f"{j}.{opt}")
        #get answer
        choice=input("Your answe(1-4):")
        if incorrect_options[int(choice)-1]==correct_answer:
            print("correct")
            score+=1
        else:
            print("Incorrect option")
    print(f"Final score:{score}/{len(questions)}")
run_quiz()
                    
        
        
        
    