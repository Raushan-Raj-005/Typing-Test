import time    # time module is used for time-related funs
import random 



sentences =[
    'The Brown fox jumped quickly over the lazy dogs.',
    'A journy of a thousand miles begins with a single steps.',
    'To be or not be , that is the question.',
]

def measure_accuracy(user_input, test_sentence):
    correct_chars = sum(1 for a, b in zip(user_input, test_sentence) if a ==b)
    accuracy = (correct_chars/len(test_sentence))*100 if test_sentence else 0
    return accuracy

def typing_test():
    test_sentence =random.choice(sentences)
    print("Type the following sentences as fast as you can:")
    print(test_sentence)
    input("Press enter when you are ready...")
    start_time=time.time()   #Measure the start time in sec
    user_input = input("\nStart typing:\n")
    end_time=time.time()  #Measure the end time in se
    time_taken=end_time-start_time
    # time_taken_in_minutes=time_taken /60
    word_count =len(test_sentence.split())
    
    print("Results:")
    # print(f"Time taken: {time_taken_in_minutes} minutes")
    print(f"Time taken: {time_taken} seconds")
    print(f"Word typed: {word_count}")
    print(f"Typing speed: {word_count/(time_taken /60):.2f}Word per minutes")
    accuracy = measure_accuracy(user_input, test_sentence)
    print(f"Accuracy:{accuracy:.2f}%")
    

typing_test()