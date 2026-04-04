# Author: Jojo (JxJo) 



# Initialization
import random 
import sys
from PyQt6.QtWidgets import QApplication
from PyQt6 import QtWidgets
from qt_app.UI.window_ui import Ui_MainWindow

print("\nWelcome to the Random Words Generator, a program to where you generate random words or even gibberish ones based on how many letters in a word. \nTo exit this program simply press Ctrl-C or type 'exit'")



def generateRandomWord(ans: str, isGui: bool):
  letters = ("a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z")
  letter_array = [random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters), random.choice(letters)]
  if isGui == False:
    try:

      # If the user chose the following answers, combine those letters from the array into a word in the output
      if ans.isdigit() == True and ans == "1": # 3 Letters
        word = f"Random word: {"".join(letter_array[0])}{"".join(letter_array[1])}{"".join(letter_array[2])}"

      elif ans.isdigit() == True and ans == "2": # 4 Letters
        word = f"Random Word: {"".join(letter_array[0])}{"".join(letter_array[1])}{"".join(letter_array[2])}{"".join(letter_array[3])}"

      elif ans.isdigit() == True and ans == "3": # 5 Letters
        word = f"Random Word: {"".join(letter_array[0])}{"".join(letter_array[1])}{"".join(letter_array[2])}{"".join(letter_array[3])}{"".join(letter_array[4])}"
        
      return word
    except:
       print("Invalid Answer")
  # Otherwise, do nothing but the exact same thing 
  else:
    if ans.isdigit() == True and ans == "1":
      word = f"Random word: {"".join(letter_array[0])}{"".join(letter_array[1])}{"".join(letter_array[2])}"

    elif ans.isdigit() == True and ans == "2":
      word = f"Random word: {"".join(letter_array[0])}{"".join(letter_array[1])}{"".join(letter_array[2])}{"".join(letter_array[3])}"

    elif ans.isdigit() == True and ans == "3":
      word = f"Random word: {"".join(letter_array[0])}{"".join(letter_array[1])}{"".join(letter_array[2])}{"".join(letter_array[3])}{"".join(letter_array[4])}"
    
    return word


# Code Logic, listen i know this is toby fox levels of spaghetti code (if ykyk), but if it works it works 
try:
  while True:
    ans = input("\nChoose your mode:\n1. Gui Mode\n2. Non-Gui Mode\n")
    """
     The Logic is simple: 
     
     If the user chooses the gui option, the gui will load up for the user to interact, otherwise, 
     if the user chooses the second option which is the non gui then they'll interact using the python input stuff
    """

    isGui = False
    if ans.isdigit() and ans == "1": # GUI Option
      print("\nGui mode selected!")
      isGui = True
      class MainWindow(QtWidgets.QMainWindow, Ui_MainWindow): # Setup a window class along with the converted python code from a qt .ui file 
        def __init__(self, parent=None):
          super(MainWindow, self).__init__(parent=parent)
          self.setupUi(self)
          random_word_label = self.random_word_label

          btns = [self.three_letter_btn, self.four_letter_btn, self.five_letter_btn]
          
          def three_ltr_toggled():
            rdbtn = self.sender()

            if rdbtn.isChecked(): 
              ans = "1"
              random_word = generateRandomWord(ans, isGui)
              random_word_label.setText(random_word)
              print(f"\n{random_word}")

          def four_ltr_toggled():
            rdbtn = self.sender()
            
            if rdbtn.isChecked():
              ans = "2"
              random_word = generateRandomWord(ans, isGui)
              random_word_label.setText(random_word)
              print(f"\n{random_word}")

          def five_ltr_toggled():
            rdbtn = self.sender()

            if rdbtn.isChecked():
              ans = "3"
              random_word = generateRandomWord(ans, isGui)
              random_word_label.setText(random_word)   
              print(f"\n{random_word}")

          btns[0].toggled.connect(three_ltr_toggled)
          btns[1].toggled.connect(four_ltr_toggled)
          btns[2].toggled.connect(five_ltr_toggled)
          
          
      # Initialize the application by creating a QApplication instance, showing the Window class and executing the app 
      if __name__ == "__main__":
        app = QApplication(sys.argv)

        window = MainWindow()

        window.show()

        app.exec()
        
      del app # Delete the instance to make sure we don't get into a crash when we try to select the gui option again haha

    elif ans.isdigit() and ans == "2": # Non-Gui Option
      print("\nNon-Gui mode selected!")
      isGui = False
      try:
        ans = input("How many random letters do you want in a word?\n1. Three\n2. Four\n3. Five\n")
        word = generateRandomWord(ans, isGui)
        if ans.isdigit() and ans == "1": 
          print(f"{word}")

        elif ans.isdigit() and ans == "2": 
          print(f"{word}")
          
        elif ans.isdigit() and ans == "3": 
          print(f"{word}")

      except KeyboardInterrupt:
        print("\nProgram exited")
        break
    elif ans.isdigit() == False and ans == "exit": # If the user typed "exit", terminate the program
      print("\nProgram Exited")
      sys.exit(0)
    else: 
      print("\nInvalid option")

except KeyboardInterrupt:
  print("\nProgram Exited")
  sys.exit(0)
