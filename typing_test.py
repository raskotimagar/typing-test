import tkinter as tk
from timeit import default_timer as timer
import random

class typingTest:
    def __init__(self, root): # initializes the python application and UI
        self.root = root
        self.root.title("Typing Test")
        self.root.geometry("900x900")
        self.sentences = [
            "I've learned that people will forget what you said, people will forget what " \
            "you did, but people will never forget how you made them feel.",
            
            "To live is the rarest thing in the world, Most people exist, that is all.",
            
            "It is better to be hated for what you are, than to be loved for what you are not.",
            
            "Your time is limited, so don't waste it living someone else's life.",
            
            "Be yourself; everyone else is already taken.",
            
            "When I was in solitary confinement, I knew that I was together with all sentient beings " \
            "in innumerable worlds. Even though I seemed alone in a small, enclosed room, actually " \
            "I was in company with many ants who found their way inside, and there were many insects " \
            "around the hut who created all kinds of sound in the evening.",
            
            "Men are disturbed not by the things, but by the principles and notions which they form " \
            "concerning things.",
            
            "Out of the mountain of despair, a stone of hope. With this faith, we will be able to " \
            "hew out of the mountain of despair a stone of hope. With this faith, we will be able " \
            "to transform the jangling discords of our nation into a beautiful symphony of brotherhood.",
            
            "Do not indulge in dreams of having what you have not, but reckon up the chief of the " \
            "blessings you do possess, and then thankfully remember how you would crave for them if " \
            "they were not yours.",
            
            "I am not afraid of storms, for I am learning how to sail my ship. The waves may beat " \
            "against the vessel, but they cannot break what has been forged in the fires of adversity " \
            "and self-reliance.",
            
            "If you are pained by any external thing, it is not this thing that disturbs you, but " \
            "your own judgment about it. And it is in your power to wipe out this judgment now. But " \
            "if anything in your own disposition gives you pain, who hinders you from correcting " \
            "your principle?",
            
            "The happiness of your life depends upon the quality of your thoughts: therefore, guard " \
            "accordingly, and take care that you entertain no notions unsuitable to virtue and " \
            "reasonable nature.",
            
            "We do not see things as they are, we see them as we are. For our perception is shaped " \
            "by the intricate web of our past experiences, our hidden fears, and our most fervent hopes.",
            
            "I never found the companion that was so companionable as solitude. We are for the most " \
            "part more lonely when we go abroad among men than when we stay in our chambers, for we are " \
            "a part of the whole, and solitude allows us to hear the universe speak.",
            
            "The man who moves a mountain begins by carrying away small stones. So it is with the " \
            "cultivation of inner peace; it is not achieved in a single grand gesture, but through the " \
            "quiet, persistent practice of observing one's own mind without judgment.",
            
            "Life is never made unbearable by circumstances, but only by lack of meaning and purpose. " \
            "When we are no longer able to change a situation, we are challenged to change ourselves, " \
            "to find the depth of strength that lies waiting in the human spirit.",
            
            "The most beautiful experience we can have is the mysterious. It is the fundamental emotion " \
            "that stands at the cradle of true art and true science. He who can no longer pause to wonder " \
            "and stand rapt in awe is as good as dead; his eyes are closed.",
            
            "Have patience with everything that remains unsolved in your heart. Try to love the questions " \
            "themselves, like locked rooms and like books written in a foreign tongue. Do not now seek the " \
            "answers, which cannot be given you because you would not be able to live them.",
            
            "Nature does not hurry, yet everything is accomplished. The river cuts through rock not by its " \
            "power, but by its persistence; it flows day and night, unceasingly, until the hardest stone " \
            "yields to its gentle, unwavering will.",
            
            "The journey of a thousand miles begins with a single step. But what they don't tell you is that " \
            "the second step is harder than the first, and the third harder still, until one day you look back " \
            "and realize the mountain you've climbed was built from your own perseverance.",
            
            "You must be the change you wish to see in the world. This is not merely about grand gestures or " \
            "public declarations, but about the small, consistent choices we make each day that accumulate " \
            "into the character of our lives and the quality of our world.",
            
            "The only true wisdom is in knowing you know nothing. This recognition opens the mind to perpetual " \
            "learning, to the humility required for growth, and to the curiosity that makes life an endless " \
            "adventure of discovery and understanding.",
            
            "In the midst of chaos, there is also opportunity. For it is when our comfortable routines are " \
            "shattered that we are forced to see with new eyes, to build anew, and to discover strengths " \
            "we never knew we possessed in the quiet stability of ordinary life."
        ]

        self.start_time = None
        self.setup_ui()


    def setup_ui(self): # setup the graphical user interface
        # Setup UI components
        self.sentence = random.choice(self.sentences)
        self.label_sentence = tk.Label(self.root, text=self.sentence, font=("Monospace", 15), wraplength =500)
        self.label_sentence.pack(pady=30)
        self.lable_prompt = tk.Label(self.root, text="Please type the following sentence to calcuate WPM : ",
        font=("Monospace", 11))
        self.lable_prompt.pack()
        self.entry = tk.Entry(self.root, width=50)
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", lambda event: self.check_score()) #Enter to submit

        self.button_done = tk.Button(self.root, text="Submit", command=self.check_score, width=13, bg="pink" )
        self.button_done.pack(pady=5)

        self.button_retry = tk.Button(self.root, text="Restart", command=self.restart_test, width=11, bg="blue")
        self.button_retry.pack(pady=5)

        self.result_label = tk.Label(self.root, text="", font=("Monospace", 12))
        self.result_label.pack(pady=20)

        self.start_time = timer() # Start the timer when the UI finishes loading

        
    def check_score(self): # calculates words per minute
        typed_text = self.entry.get()
        if typed_text == self.sentence:
            end_time = timer()
            time_taken = round(end_time - self.start_time, 2)
            words = len(self.sentence.split())
            wpm = round((words/ time_taken)*60, 2)
            self.result_label.config(text=f"Time: {time_taken} sec | WPM: {wpm}", fg="green")
        else:
            self.result_label.config(text="Incorrect. Please type again : D", fg="red")


    def restart_test(self): # restart the test and start with new sentence
        self.sentence = random.choice(self.sentences)
        self.label_sentence.config(text=self.sentence)
        self.entry.delete(0, tk.END) # clear input
        self.result_label.config(text="")
        self.start_time = timer() #restart the timer


if __name__ == "__main__":
    root = tk.Tk()
    app = typingTest(root)
    root.mainloop()
